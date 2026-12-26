# `CONCEPT-EQUIPOISE` (`EQUIPOISE`) — Balanced Equilibrium Across Code Towers, Centered Displays & Spinodal Flow

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Concepts & Continuum](README.md)** · ← [Index & Bijection](INDEX_DOSSIER.md) \| [PRCT Cocycle](PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: Balanced Equilibrium Across Code Towers, Centered Displays, Mutually Constraining Systems, Relative Motion & Spinodal Phase Separation

## 1. Equipoise, motion and the return of a state

**Which motions share an entire energy history?** In the storage law $q'=p$ and $p'=-q-p$, the energy $H=(q^2+p^2)/2$ satisfies $H'=-p^2$ and $H''=2p(q+p)$. The 25 integer points are initial states for this calculation. The differential equation continues in the plane.

On the shell $H=5/2$ all eight signed arrangements of 1 and 2 occur. The points $(-2,-1)$ and $(-2,1)$ move horizontally in opposite directions. Their energy slopes agree at $-1$ while their second derivatives are $6$ and $-2$. Across the shell the pairs $(H',H'')$ are $(-1,6),(-1,-2),(-4,12),(-4,4)$. Each belongs to exactly one antipodal pair. Indeed $H'$ fixes the magnitude of $p$ and together they fix $pq=H''/2+H'$. The simultaneous reversal $(q,p) \mapsto (-q,-p)$ preserves both.

Even an exact continuous record of energy cannot separate those antipodes. Negating a trajectory solves the same linear equation from the opposite point. By uniqueness the trajectories remain negatives at each common time, so their energies agree throughout. With signed $p$ available, $q=H''/(2p)-p$ on this shell. At $p=0$ the division fails. The instantaneous acceleration still gives $q=-p'-p$. The table below includes that acceleration in its vector field. Calling one column primary specifies a table layout.

**What returns through a projection?** Every attained value has at least one witness. Choosing a representative reproduces that value while possibly losing the occurrence. A proposed consequence is recoverable there exactly when it agrees throughout each fibre. Necessity follows by substitution. For sufficiency the common value on the fibre is unique, even without a simultaneous choice of representatives. For any family of proposed routes, require each agreement in its own target on the same occurrence wherever the routes are jointly defined. A sum could cancel disagreements, and many targets admit no addition. A missing route leaves its agreement untested.

**What centering loses.** For $y=(1,4,2,8,5,7)$ the total is $d=27$. The display $E(h)=6y(h)-d$ gives $(-21,-3,-15,21,3,15)$ with zero sum. Adding one to every entry changes the total to 33 and preserves the display. Every uniform shift cancels in this way, and equality of displays forces a uniform shift by subtraction. The total selects the original vector through $y(h)=(E(h)+d)/6$. The layer cuts $3,6,9$ in the code embeddings and the cyclic carries in the lifted nines complement below have their own domains and return laws.

- **Mathematical Insight (`CONCEPT-EQUIPOISE`)**: Unites `{3,6,9}` cuts, centered display `E(h) = m*y(h) - d`, spinodal cancellation `V_stat/tau_amp = gamma*theta*lambda`, scale-symmetric lever count `Delta = floor(mu*x_0/W) - floor(C/W) = floor(mu*x_L/M) - floor(C/M)` (`Delta + Delta_bar = mu`), dual-face bends `(P, P_bar)`, `(a+2)*k^2 > 2*x_0`, `3*Delta_r = 3*Delta_s - (u_s+1) + xi*mu_r`, `bits(u)_k ^ r_k ^ delta_k = 0`, and lifted 5-tuple nines-complement `J(S,U,A,c,z)` (`999,999` carry inverse).
- **7-Bit Complement & Parity Geometry**: `0x45` ('E') $\oplus \mathtt{0x7F} = \mathtt{0x3A}$ (':'; `69 + 58 = 127`, bit-weights `3 + 4 = 7`) — distinct from carrier exclusion ($E = 17$).
- **Concrete Picture (`CONCEPT-EQUIPOISE` on `passive storage balance`)**: The state `(-2,-1)` has velocity vector `(-1,3)`. At `(2,1)` the vector is `(1,-3)`. The two states have equal energy histories. Their vector fields fix the signed states separately. A different motion persists in the Markov flux split below, where zero net balance allows internal circulation.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Arithmetic · Logic · Description) |
|---|---|---|
| **`CONCEPT-EQUIPOISE`** | Groups states by equal energy shells `q^2 + p^2`, omitting phase-space angle and damping rate. | Pairs energy shells with damped velocity `(p, -q - p)` while maintaining zero-sum centering, scale-symmetric lever equipoise, and Markov symmetric/circulation flux splitting. |

- **Minimal Executable Witness (`interaction_constitution:passive_storage_balance`, $|K| = 25$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `(-2, -1)` retains $|H(p)| = 8$ compatible candidates (`1` reference state + **$U = 7$ unresolved aliases**) and leaves **$E = 17$ excluded states** ($U + E = 7 + 17 = 24 = M(x)$), with **$|N(R)| = 125$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 7$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "CONCEPT-EQUIPOISE"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `(-2, -1)` | `5/2` | `((-1, 3), -1, -1)` | **Reference State** ($x \in H(\Omega; x)$) |
| `(-2, 1)` | `5/2` | `((1, 1), -1, 1)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `(-2, -2)` | `4` | `((-2, 4), -4, -2)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `(-2, 0)` | `2` | `((0, 2), 0, 0)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`CONCEPT-EQUIPOISE`) |
|---|---|
| **Identifier & Notation** | `CONCEPT-EQUIPOISE` (`EQUIPOISE`) — **Balanced Equilibrium Across Code Towers, Centered Displays, Mutually Constraining Systems** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x45` (`69`, `0b1000101`, 4-bit codeword `0001`) $\leftrightarrow$ `0x3A` (`58` = `':'`; `69 + 58 = 127`, bit weight `3 + 4 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:passive_storage_balance` ($\lvert K \rvert = 25$, $\lvert H(p) \rvert \in [1, 8]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `(-2, -1)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(q, p) in passive_storage_balance (\|K\| = 25), scale-symmetric Delta = floor(mu*x_0/W) - floor(C/W), & 5-tuple J(S,U,A,c,z)` \| **Evaluation**: `O(EQUIPOISE) = (D(x; J) = 0, Delta = floor(mu*x_0/W) - floor(C/W) = floor(mu*x_L/M) - floor(C/M), J(S,U,A,c,z))` \| **Difference**: `Delta + Delta_bar = mu (Delta_bar > 0 for mu > 0), 3*Delta_r = 3*Delta_s - (u_s+1) + xi*mu_r, & 999999 carry inverse` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | **Layer-Break Shift & Code Parity Checks**: Gap counter $\beta(7, 10; x) = \lfloor 3x/7 \rfloor \in \{0, 1, 2, 3\}$ indexing transitions across the `{3, 6, 9}` cuts (`1/3, 2/3, 1`), paired with the 4 parity checks of `[10,6,4]` / `[8,4,4]` and 3 parity checks of `[7,4,3]`. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | **Floor-Section Embedding Across `{3, 6, 9}`**: $s_{7,10}(x) = \lfloor 10x/7 \rfloor = x + \beta(7, 10; x) \in V = \{0, 1, 2, 4, 5, 7, 8\}$, embedding `[7,4,3]` ($\lvert V\rvert=7$) and `[8,4,4]` ($q_0..q_7 = (0,1,2,4,5,7,8,10)$) inside quaternary `[10,6,4]` by the labeling in Clause IV. |
| **Kernel Residual ($\ker(q; s)$)** | Four non-zero structures preserved inside equilibrium rather than collapsed: **Omitted Layer-Break Cuts `C = {3, 6, 9}` at `1/3, 2/3, 1`**: The floor section $V = \{0, 1, 2, 4, 5, 7, 8\}$ omits `3, 6, 9`, separating `[0, 1, 2]`, `[4, 5]`, `[7, 8]` and marking three abstraction boundaries: stripping semantic truth models to retain syntactic derivations at `3`, stripping concrete element representations to retain signature arities at `6`. |
| **Annihilator ($C \cdot E = 0$) & Closure** | **Orbit-Sum and Fluctuation Projectors (`rank A = 3, rank B = 6, A B = 0`)**: On the 9-element contact table `{6,9,15} x {6,9,15}`, $A = I + P + P^2$ (`rank 3`) and $B = 3I - A$ (`rank 6`) satisfy $A B = 0$, annihilating each other's images (`rank A + rank B = 9`). \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (joint agreement has $U = 0$; aliases $U=7$, excluded $E=17$, $U+E=24$, forbidden joint pairs $\lvert N(R) \rvert = 125$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Signed balance profile $D(h)$ (`0` at equilibrium), extended `[8,4,4]` & `[7,4,3]` Hamming weight enumerators, multiples of three $3n$ (`{3, 6, 9, ...}` layer cuts), cyclic period-6 reptend digits of $1/7 = 0.\overline{142857}$, and unit conservation sequence $1, 1, 1, \dots$ \| **Complementary**: Integers coprime to $3$ ($1, 2, 4, 5, 7, 8, \dots$ — the 7 attained `[7,4,3]` positions $V$ between `{3, 6, 9}`), non-zero remainder displacement $r' - r$ under moving bound, and nonlinear Boolean function count $2^{2^n} - 2^{n+1}$ \| `python3 methodologies/implicative_math_engine.py --lookup "CONCEPT-EQUIPOISE"` |

An additive quotient with a section gives [exact residual reconstruction](../RESIDUAL/RESIDUAL_DOSSIER.md); a split exact sequence additionally requires an additive section.

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `E` (`U+0045` = 69 = `0x45`, 7-bit `0b1000101`, `[7,4,3]` codeword `0x55`, syndrome `5`, leader `0x10`, 7-bit complement `0x7F ^ 0x45 = 0x3A` = `':'`); `=` (`U+003D` = 61 = `0x3D`, 7-bit `0b0111101`, `[7,4,3]` codeword `0x2D`, syndrome `5`, leader `0x10`, 7-bit complement `0x7F ^ 0x3D = 0x42` = `'B'`); `0` (`U+0030` = 48 = `0x30`, 7-bit `0b0110000`, `[7,4,3]` codeword `0x34`, syndrome `3`, leader `0x04`, 7-bit complement `0x7F ^ 0x30 = 0x4F` = `'O'`); `P` (`U+0050` = 80 = `0x50`, 7-bit `0b1010000`, `[7,4,3]` codeword `0x52`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x50 = 0x2F` = `'/'`); `3` (`U+0033` = 51 = `0x33`, 7-bit `0b0110011`, `[7,4,3]` codeword `0x33`, syndrome `0`, leader `0x00`, 7-bit complement `0x7F ^ 0x33 = 0x4C` = `'L'`); `6` (`U+0036` = 54 = `0x36`, 7-bit `0b0110110`, `[7,4,3]` codeword `0x34`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x36 = 0x49` = `'I'`); `9` (`U+0039` = 57 = `0x39`, 7-bit `0b0111001`, `[7,4,3]` codeword `0x19`, syndrome `6`, leader `0x20`, 7-bit complement `0x7F ^ 0x39 = 0x46` = `'F'`); `,` (`U+002C` = 44 = `0x2C`, 7-bit `0b0101100`, `[7,4,3]` codeword `0x2D`, syndrome `1`, leader `0x01`, 7-bit complement `0x7F ^ 0x2C = 0x53` = `'S'`); `]` (`U+005D` = 93 = `0x5D`, 7-bit `0b1011101`, `[7,4,3]` codeword `0x55`, syndrome `4`, leader `0x08`, 7-bit complement `0x7F ^ 0x5D = 0x22` = `'"'`)

### Domain & Projection Structure

- **Full Domain ($K$)**: Unites nine mathematical realizations of equilibrium:
  1. **Layer-Break Cuts at `{3, 6, 9}` Across `1/3, 2/3, 1` in `[10, 6, 4]` $\leftrightarrow$ `[8, 4, 4]` $\leftrightarrow$ `[7, 4, 3]`**: On the 10-slot carrier `0..9`, the 7 attained positions $V = \{0, 1, 2, 4, 5, 7, 8\}$ split into three interval layers `[0, 1, 2]`, `[4, 5]`, `[7, 8]` separated by the omitted gap set $C = \{3, 6, 9\}$ at normalized fractions `1/3, 2/3, 1`.
  2. **Centered Integer Equilibrium Display $E(h) = m y(h) - d$ on Typed Codomain $Y_E$**: For any width-$m$ display vector $y = (y_0, \dots, y_{m-1}) \in \mathbb{Z}^m$ with total $d = \sum_{h=0}^{m-1} y(h)$, the centered equilibrium vector $E(h) = m y(h) - d$ satisfies $\sum_{h=0}^{m-1} E(h) = 0 \in Y_E$ and $E(h) \equiv -d \pmod m$, keeping display equilibrium $0 \in Y_E$, cocycle residual identity $0 \in Y_R$, and Euclidean remainder $r = 0$ strictly separated on their own typed carriers.
  3. **9-Slot Centered Frame with Opposite-Contact Involution**: A 9-position frame centered at index `s = 4` (`L = R = 4` flanking slots, signed center `2s - (N-1) = 0`, ratio `4/8 = 1/2`), balanced by the 8-element fixed-point-free opposite-contact involution $\delta \in \{-4,-3,-2,-1,1,2,3,4\}$, $o(\delta) = -\delta$.
  4. **Mutually Constraining Observation Families $\mathrm{Eqp}_{(O,E)}$**: For observation maps $O_i : K \to Y_i$ with joint compatibility relation $E_D \subseteq \prod_{i \in I} Y_i$, the equilibrium locus $\mathrm{Eqp}_{(O,E)} = \{x \in K : (O_i(x))_{i \in I} \in E_D\}$ lets arrays constrain each other directly via witnessed cross-relations and impossible joint pairs $N(R) = U(R) \setminus A(R)$ without imposing artificial ambient container walls.
  5. **Joint Zero-Disagreement Core $H(\Omega; x)$**: States $y \in K$ with empty disagreement signature across all available observations ($U(x; J) = 0$, $E(x; J) = M(x)$).
  6. **Extended `[8,4,4]` Codeword Equilibrium & `[7,4,3]` Pinned Puncture Residual**: Every 8-bit word $f \in \mathbb{F}_2^8$ decomposes uniquely at pin $r$ into its even-parity zero-moment `[8,4,4]` codeword $C_r \in \mathrm{RM}(1,3)$ (`parity = 0, moment = 0`) and its `[7,4,3]` puncture residual $\nabla_r f = (1+S)e_r + e_{r+s}$ ($f = C_r \oplus \nabla_r f$).
  7. **Relative Motion Decomposition**: Relative displacement $D - h = m(q' - q) + (r' - r)$, step-cut mass difference $D(h) - D(h-1) = 2\nu_{m-h}$, two-path transport residual $R_{(c,d)}$, bilinear finite difference $\Delta F = C\Delta E + E\Delta C + \Delta C\Delta E - \Delta S$, and energy-conserving skew-symmetric quadratic advection $N_i(a) = -\sum_{j,k} C_{ijk} a_j a_k$ ($C_{ijk} = -C_{kji}$, $a \cdot N(a) = 0$).
  8. **Penumbral Precipitation & Conserved Cahn–Hilliard Spinodal Flow**: Discrete alias precipitation $\Delta E(x; J) = -\Delta U(x; J)$ as new observations shrink $H(x; J) \setminus H(\Omega; x)$, together with conserved gradient flow $c_t = -\gamma L \nabla\Psi(c)$ across the spinodal threshold $a_\lambda = \frac{\theta}{c_0(1-c_0)} - 2 + \kappa\lambda = 0$.
  9. **Scale-Symmetric, Dual-Face & All-Splits Lever Equipoise**: Unites the scale-symmetric count form $\Delta = \lfloor \mu x_0/W\rfloor - \lfloor C/W\rfloor = \lfloor \mu x_L/M\rfloor - \lfloor C/M\rfloor$ ($\Delta \equiv -C\cdot W^{-1} \pmod\mu$, rung decrement $c = \lceil C/W\rceil < k/3 + 1$), shared dual-face mass $\Delta + \bar{\Delta} = \mu$ ($W\Delta = \mu u - C$ vs. $W\bar{\Delta} = \mu\bar{u} + Z$, $\bar{\Delta} > 0$ for $\mu > 0$), dual bend ratios $(P, \bar{P})$, negative staircase bound $w \le S(L+1, k)/(3^k - 2^L) - 1$, count-vs.-size criterion $(a+2)k^2 > 2x_0$, Whole/Sub tree return $3\Delta_r = 3\Delta_s - (u_s+1) + \xi\mu_r$ ($r = 1s$, $\xi \in \{0,1,2\}$), calibrated $H$-field convolutions $\mathrm{bits}(u)_k \oplus r_k \oplus \delta_k = 0$ (`m = 8` hitting `1..7` once each; `m = 16` XOR-convolutions `276 + 180 + 20 = 476`; $\sigma = \tau$ through $17{,}087{,}914$, cycles in $\mathbb{Z}$ of length $\le 6{,}820{,}118$ equal to the `5` known cycles), and the lifted 5-tuple nines-complement involution $J(S, U, A, c, z) = (\Omega\setminus S, 27-U, 9-A, 2-c, 1-z)$ (`999,999` carry coboundary inverse) & Markov flux split $J = \frac{1}{2}(J+J^T) + \frac{1}{2}(J-J^T)$.
- **Forward Projection ($q : K \twoheadrightarrow I_p$)**:
  1. **Layer-Break Shift & Code Parity Checks**: Gap counter $\beta(7, 10; x) = \lfloor 3x/7 \rfloor \in \{0, 1, 2, 3\}$ indexing transitions across the `{3, 6, 9}` cuts (`1/3, 2/3, 1`), paired with the 4 parity checks of `[10,6,4]` / `[8,4,4]` and 3 parity checks of `[7,4,3]`.
  2. **Centered Display Projection**: $q_{\mathrm{eq}}(y) = E = (m y_0 - d, \dots, m y_{m-1} - d)$ satisfying $\sum_{h=0}^{m-1} E(h) = 0$.
  3. **Compatibility & Codeword Projections**: $q_{(O,E)}(x) = [(O_i(x))_{i \in I} \in E_D]$ selecting $\mathrm{Eqp}_{(O,E)}$, signature projection $\Sigma(x; y) \cap J$, and $q_{\mathrm{RM}}(f; r) = C_r = f \oplus \nabla_r f \in \mathrm{RM}(1,3)$.
- **Right-Inverse Section ($s : I_p \hookrightarrow K$)**:
  1. **Floor-Section Embedding Across `{3, 6, 9}`**: $s_{7,10}(x) = \lfloor 10x/7 \rfloor = x + \beta(7, 10; x) \in V = \{0, 1, 2, 4, 5, 7, 8\}$, embedding `[7,4,3]` ($|V|=7$) and `[8,4,4]` ($q_0..q_7 = (0,1,2,4,5,7,8,10)$) inside quaternary `[10,6,4]` by the labeling in Clause IV.
  2. **Exact Display Reconstruction Section**: Given centered equilibrium vector $E$ and conserved total $d = \sum_{h=0}^{m-1} y(h)$, $s(E, d)_h = (E(h) + d)/m = y(h)$.
  3. **Centered Frame & Uniform Spinodal Equilibrium**: Unfilled center pivot $s = 4$ with balanced flanks $L = R = 4$, and uniform concentration $c_i = c_0 = \frac{1}{n}\sum_j c_j \in \ker(L)$.
- **Kernel Residual ($\ker(q; s)$)**: Four non-zero structures preserved inside equilibrium rather than collapsed:
  1. **Omitted Layer-Break Cuts `C = {3, 6, 9}` at `1/3, 2/3, 1`**: The floor section $V = \{0, 1, 2, 4, 5, 7, 8\}$ omits `3, 6, 9`, separating `[0, 1, 2]`, `[4, 5]`, `[7, 8]` and marking three abstraction boundaries: stripping semantic truth models to retain syntactic derivations at `3`, stripping concrete element representations to retain signature arities at `6`, and lifting strict set equality to higher path spaces at `9`.
  2. **Typed Zero Separation**: Display equilibrium $0 \in Y_E$, cocycle residual identity $0 \in Y_R$, and Euclidean remainder $r = 0$ occupy separate typed carriers and are never conflated without an explicit intertwiner.
  3. **Internal Circulation Under Zero Vertex Net Balance**: On a directed 3-cycle `(0->1, 1->2, 2->0)`, a unit circulation `(1, 1, 1)` has zero net divergence at every vertex (`inflow - outflow = 0`) and zero endpoint potential sum, yet its internal flow state `(1, 1, 1)` is strictly non-zero.
  4. **Conserved Total $d = \sum y(h)$ & Pin $r$**: Centering $E(h) = m y(h) - d$ kills uniform shifts $y(h) \mapsto y(h) + c$, so $d$ must be kept alongside $E$; similarly, in $f = C_r \oplus \nabla_r f$, changing pin $r \mapsto r'$ shifts $C_r \mapsto C_{r'}$ whenever the syndrome is non-zero.

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

**Clause I — Centered Integer Display Equilibrium ($E(h) = m y(h) - d$, $\sum E(h) = 0$)**
- Raw display values $y = (y_0, \dots, y_{m-1})$ carry an aggregate sum $d = \sum_{h=0}^{m-1} y(h)$. Scaling by $m$ and subtracting $d$ defines the exact integer equilibrium vector:

$$E(h) = m y(h) - d, \qquad \sum_{h=0}^{m-1} E(h) = m\sum_{h=0}^{m-1} y(h) - m d = 0, \qquad E(h) \equiv -d \pmod m, \qquad y(h) = \frac{E(h) + d}{m}.$$

Every component $E(h)$ measures exact integer deviation from the row mean while preserving $-d \bmod m$ in its modular residue.
- In a 9-slot centered frame (`N = 9`, center index `s = 4`, `L = R = 4`), leaving the center position unfilled keeps the 8 surrounding displacements $\delta \in \{-4,-3,-2,-1,1,2,3,4\}$ under a fixed-point-free opposite-contact involution $o(\delta) = -\delta$.

**Clause II — Mutually Constraining Observation Families Without External Container Walls**
- Instead of imposing an arbitrary ambient bounding box, for observation families $O_i : K \to Y_i$ with images $I_i = \mathrm{im}(O_i)$, the marginal product grid is $U(R) = \prod_i I_i$, the attained equilibrium compatibility locus is $\mathrm{Eqp}_{(O,E)} = \{x \in K : (O_i(x))_{i \in I} \in E_D\}$ (`A(R)`), and the forbidden combinations form $N(R) = U(R) \setminus A(R)$.
- Each subsystem $X_A$ is bounded solely by the participating companion subsystems $X_B$ via witnessed joint tuples. Pairwise projections alone on a 4-bit space preserve only $\binom{4}{2} = 6$ two-coordinate constraints and miss higher-order multi-way constraints; retaining multi-way witnesses preserves the full structure.

**Clause III — Decomposition Through Relative Motion & Conserved Cahn–Hilliard Curvature Cancellation**
- **Relative Motion Decomposition**: When a state $x = a + m q + r$ shifts by $D = x' - x$ while its relative origin $a$ shifts by $h = a' - a$, the relative displacement $D - h$ splits cleanly into discrete quotient steps $\kappa = q' - q$ and intra-cell remainder shift $r' - r$:

$$D - h = m(q' - q) + (r' - r), \qquad q' - q = \left\lfloor \frac{r + D - h}{m} \right\rfloor = \kappa, \qquad r' = (r + D - h) \bmod m.$$

Co-moving shifts ($D = h$) keep $\kappa = 0$ and $r' = r$; relative motion ($D \ne h$) generates discrete carry jumps $\kappa$ and phase shifts $r' - r$. Similarly, cut motion yields $D(h) - D(h-1) = 2\nu_{m-h}$, coupled parameter/state motion yields $\Delta F = C\Delta E + E\Delta C + \Delta C\Delta E - \Delta S$, and skew-symmetric quadratic advection $N_i(a) = -\sum_{j,k} C_{ijk} a_j a_k$ ($C_{ijk} = -C_{kji}$) satisfies $a \cdot N(a) = 0$ (conserving quadratic energy while redistributing mode covariance).
- **Discrete & Continuous Spinodal Precipitation**: On finite domains, adjoining a new observation $J \to J'$ precipitates candidates with disagreements in $J' \setminus J$ out of the look-alike shell $H(x; J) \setminus H(\Omega; x)$ into excluded states via $\Delta E(x; J) = -\Delta U(x; J)$. On a weighted graph with incidence matrix $B$ ($\mathbf{1}^T B = 0$) and Laplacian $L = B\,\mathrm{diag}(w_e) B^T$, the conserved Cahn–Hilliard / regular-solution flow

$$\Psi(c) = \sum_{i=1}^n \Bigl[\theta\bigl(c_i \log c_i + (1-c_i)\log(1-c_i)\bigr) + c_i(1-c_i)\Bigr] + \frac{\kappa}{2}\,c^T L c, \qquad c_t = -\gamma L \nabla\Psi(c)$$

conserves total mass ($\mathbf{1}^T c_t = 0$) and linearizes around uniform equilibrium $c_0$ on eigenmode $L v_\lambda = \lambda v_\lambda$ ($\lambda > 0$) with mode curvature $a_\lambda = \frac{\theta}{c_0(1-c_0)} - 2 + \kappa\lambda$: unstable modes ($a_\lambda < 0$) spontaneously phase-separate, while stable modes ($a_\lambda > 0$) have relaxation times $\tau_{\mathrm{amp}}(\lambda) = \frac{1}{\gamma \lambda a_\lambda} = 2\tau_{\mathrm{var}}(\lambda)$ and stationary thermal variance $V_{\mathrm{stat}}(\lambda) = \frac{\theta}{a_\lambda}$ whose ratio **cancels free-energy curvature $a_\lambda$ identically**:

$$\frac{V_{\mathrm{stat}}(\lambda)}{\tau_{\mathrm{amp}}(\lambda)} = \gamma\,\theta\,\lambda.$$

**Clause IV — `{3, 6, 9}` Layer-Break Cuts (`1/3, 2/3, 1`) Interlocking `[10, 6, 4]`, `[8, 4, 4]`, and `[7, 4, 3]`**
- For any base $B \ge m \ge 2$ with gap count $s = B - m = 3$ and $B \equiv 1 \pmod 3$, the floor embedding $Q_{B,m}(w) = \lfloor B w / m \rfloor$ omits the three ceiling cuts $\lceil B j / 3 \rceil - 1 = \frac{B-1}{3}, \frac{2(B-1)}{3}, B-1$ ($j = 1,2,3$) at normalized positions **`1/3, 2/3, 1`**. At $(B, m) = (10, 7)$, these evaluate to `{3, 6, 9}`, splitting $V = \{0, 1, 2, 4, 5, 7, 8\}$ into `[0, 1, 2]` ($\beta=0$), `[4, 5]` ($\beta=+1$), and `[7, 8]` ($\beta=+2$) with gap indicator $z = (0,0,1,0,1,0,1)$ active at 1-based seats `{3, 5, 7}`.
- The first two codes are binary. For the third, identify the boundary 10 with the extra parity position 9 by a separate labeling. Place labels 0 through 7 at decimal slots (9,0,1,2,4,5,7,8). Extend the check columns (1,x) to the four-element field with a²=a+1 and add (0,1,a,0) and (0,0,1,a) at 3 and 6. Binary entries force both new symbols to vanish by comparing coefficients of a. This returns the old code. A binary six-bit extension would give 64 disjoint balls of size ten in 512 places after puncturing, an impossibility.
  - **`[7, 4, 3]`**: Length `7` ($|V| = 7$ attained slots after puncturing `{3, 6, 9}`), dimension `4`, minimum distance `3` (weight-3 Fano lines), `3` parity checks.
  - **`[8, 4, 4]`**: Extended 8-slot even-parity zero-moment code (`n = 8, k = 4, d = 4, 4 parity checks`), closed under the order-6 binary action $T$ ($T^6 = I$) whose nilpotent residual $N = T^3 + I$ cycles through `(9, 15, 6, 9, 15, 6)` with $\mathrm{im}\,N = \ker N = \{0, 6, 9, 15\}$.
  - **`[10, 6, 4]`**: Quaternary code on ten decimal positions (`n = 10` = `7` attained slots $\sqcup$ `3` cuts `{3, 6, 9}`, dimension `k = 6` matching the 6-digit period-6 reptend `142857`, minimum distance `d = 4`, preserving all `4` parity checks of `[8,4,4]`): $[7,4,3] \xrightarrow{(+1,0,+1)} [8,4,4] \xrightarrow{(+2,+2,0)} [10,6,4]$.

### Co-Present Coordinates Across the Shared Scene

1. **Co-Presence With [`DIGIT-3`](../NUMERALS/NUM_03_THREE_FIRST_GAP_AND_FANO_TRIAD_DOSSIER.md), [`DIGIT-6`](../NUMERALS/NUM_06_SIX_REPTEND_PERIOD_AND_SECOND_GAP_DOSSIER.md), [`DIGIT-9`](../NUMERALS/NUM_09_NINE_DECIMAL_WALL_AND_SEAM_COMPLEMENT_DOSSIER.md), [`OP-COMMA`](../OPERATORS/OP_11_COMMA_TUPLE_JOIN_DOSSIER.md), and [`OP-PAREN`](../OPERATORS/OP_01_PAREN_ENCLOSURE_DOSSIER.md)**: Defines the three normalized wall-cut positions `{3, 6, 9}` (`1/3, 2/3, 1`) and gap indicator `(0,0,1,0,1,0,1)` separating the three `[10,6,4]` intervals `[0, 1, 2]`, `[4, 5]`, `[7, 8]`.
2. **Co-Presence With [`LAT-P`](../FIELDS/03_ARITHMETIC/LAT_P_DOSSIER.md) & [`RESIDUAL`](../RESIDUAL/RESIDUAL_DOSSIER.md)**: Displacing an `[8,4,4]` codeword $C_r$ yields the pinned `[7,4,3]` puncture residual $\nabla_r f = (1+S)e_r + e_{r+s}$ and exact coboundary identity `old['residual'] ^ change['residual'] ^ section_sum['residual']`.
3. **Co-Presence With [`OP-EQUAL`](../OPERATORS/OP_17_EQUAL_EQUIPOISE_KERNEL_DOSSIER.md) (`=`), [`OP-COLON`](../OPERATORS/OP_12_COLON_SCENE_TYPE_RATIO_DOSSIER.md) (`:`), and [`LAT-B`](../FIELDS/02_LOGIC_AND_COMPOSITION/LAT_B_DOSSIER.md)**: Defines the joint zero-disagreement horizon $H(\Omega; x)$, the balanced cut $D(h) = 0$ across [`OP-COLON`](../OPERATORS/OP_12_COLON_SCENE_TYPE_RATIO_DOSSIER.md), and the zero-sum storage invariant $y_0 + y_1 + y_2 = 0$ in `passive_storage_balance` ($|K|=25$).

### Involutions, Complements & Annihilators

1. **`{3, 6, 9}` 7-Bit Complements & `10 = 7 + 3` Deck Determinant Identity**: In 7-bit ASCII, `'3'` (`0x33 = 51`), `'6'` (`0x36 = 54`), and `'9'` (`0x39 = 57`) flip under `0x7F ^ c` onto `'L'` (`76`), `'I'` (`73`), and `'F'` (`70`), while on the $10 \times 10$ circulant deck, the 7-slot attained incidence matrix $X$ ($\det X = +7$) and 3-cut complement matrix $Y = J - X$ ($\det Y = -3$) satisfy $X X^T - 4J = Y Y^T$ and $Y^{-1} = -X^{-1} + J/21$.
2. **Delimiter Complements**: `','` (`0x2C = 44`) flips under `0x7F ^ c` onto `'S'` (`0x53 = 83`), `'['` (`91`) onto `'$'` (`36`), and `']'` (`93`) onto `'"'` (`34`).
3. **Codeword & Equality Mirrors**: `'E'` (`69`) and `':'` (`58`) are both cyclic `[7,4,3]` codewords (`69 ^ 58 = 127`); `'=' ^ 'B' = 0x7F` (`61 + 66 = 127`); and `'P' ^ '/' = 0x7F` (`80 + 47 = 127`).
4. **Alias-to-Exclusion Conservation**. On a finite scene $U+E=M$ and $D(J;x)-D_{\text{full}}(x)=2U$. Shares exist for $M>0$. At zero span all three counts vanish. [How the whole fixes the span across time](../OPERATORS/OP_13_DOUBLE_SLASH_SCENE_NORM_DOSSIER.md#what-changes-when-incidents-share-time).

## 4. Zero-Net-Mass Affine Run Couple, All-Splits Return Equation & Odd-Step Logarithmic Bound

Across binary parity runs of length $L \ge 1$ under $T(x) = x/2$ (even, bit `0`) and $T(x) = (3x + 1)/2$ (odd, bit `1`), each parity word $v \in \{0, 1\}^L$ of Hamming weight $k = \mathrm{wt}(v)$ defines an exact integer affine lever:

$$W = 2^L, \qquad M(v) = 3^{\mathrm{wt}(v)}, \qquad \mu(v) = W - M(v) = 2^L - 3^{\mathrm{wt}(v)}, \qquad W x_L = M(v) x_0 + C(v),$$

For each parity word $v \in \{0, 1\}^L$, writing $(u, v_{\mathrm{end}})$ (or simply $(u, v)$ when the word is fixed) for the canonical nonnegative congruence representative $x_0 = u + W q \mapsto x_L = v_{\mathrm{end}} + M q$ ($0 \le u < W$) gives step displacement $\Delta = u - v_{\mathrm{end}}$.

1. **Zero-Net-Mass Pure Couple Law ($\sum \mu = 0,\; \sum C = L \cdot 4^{L-1}$)**:
   Summing lever masses across all $2^L$ parity words at rest cancels positive ($2^L > 3^k$) and negative ($2^L < 3^k$) lever masses identically while generating pure positive net torque:

   $$\sum_{v \in \{0,1\}^L} \mu(v) = \sum_{k=0}^L \binom{L}{k}\bigl(2^L - 3^k\bigr) = 2^L \cdot 2^L - (1 + 3)^L = 4^L - (1 + 3)^L = 0, \qquad \sum_{v \in \{0,1\}^L} C(v) = L \cdot 4^{L-1}.$$

   In mechanics, a force system with zero resultant mass ($\sum \mu = 0$) and nonzero resultant moment ($\sum C = L \cdot 4^{L-1} > 0$) is an exact **pure couple**.
2. **Three-Rulers Identity & Exact Cycle Equipoise Criterion ($\Delta = u - v = 0 \iff C = \mu u$)**:
   On any fixed parity run with canonical congruence pair $(u, v)$ ($x_0 = u + W q \mapsto x_L = v + M q$, $\Delta = u - v$), eliminating $v$ or $u$ across the three coprime scales $(W, M, \mu)$ gives the **Three-Rulers Identity**:

   $$C = W v - M u = \mu u - W \Delta = \mu v - M \Delta \qquad (\Delta = u - v).$$

   Because $W = 2^L > 0$, a run sits in **exact cycle equipoise** ($\Delta = u - v = 0$, so the minimal nonnegative start $u$ returns to itself $x_L = u$ at fixed barycenter $c = C/\mu = u$) **if and only if** $C = \mu u$ ($C - \mu u = 0$). Whenever $\mu > 0$ and $C > 0$, strict trajectory descent ($\Delta \ge 1$) holds if and only if $C$ is simultaneously a numerical-semigroup gap of both $\langle M, \mu\rangle$ and $\langle W, \mu\rangle$ (for instance at $L = 7$ on `(1,1,1,0,1,0,0)`, $(W, M, u, v, C) = (128, 81, 7, 5, 73)$ with $\mu = 47, \Delta = 2$, and $73 = 128 \cdot 5 - 81 \cdot 7 = 47 \cdot 7 - 128 \cdot 2 = 47 \cdot 5 - 81 \cdot 2$).
3. **All-Splits Return Equation — Uniting Endpoint, Route & Three-Ruler Reader Equipoise**:
   Splitting any parity run $r = a b$ of length $m \ge 2$ at any interior cut $1 \le \lvert a\rvert < m$ expresses canonical start $u_r = u_a + W_a \eta$ ($\eta = \lfloor u_r / W_a \rfloor$) in **base $2$ from the low end** and canonical arrival $v_r = v_b + M_b \xi$ ($\xi = \lfloor v_r / M_b \rfloor$) in **base $3$ from the low end**, meeting at the interior seam $v_a + M_a \eta = u_b + W_b \xi$:

   $$\Delta_r = \Delta_a + \Delta_b + \mu_a \eta + \mu_b \xi, \qquad C_r = M_b C_a + W_a C_b, \qquad \mu_r = W_b \mu_a + M_a \mu_b.$$

   This single identity unites **endpoint equipoise** ($x_L = x_0 \iff \Delta_r = 0 \iff C_r = \mu_r u_r$), **route equipoise** (all $m - 1$ bracketings $r = a b$ telescope across their interior seams to the identical displacement $\Delta_r$ with no parent cut: across all `11,098` cuts of the `789` first crossings with $3 \le m \le 16$, `0` prefixes descend on their own, `2,115` cuts have neither part descend while $\Delta_r \ge 1$, and `10,701 / 11,098` = `96.4%` are led by suffix carry $\mu_b \xi$), and **3-ruler reader equipoise** across the pairwise coprime semigroups $\langle W, M\rangle$, $\langle M, \mu\rangle$, and $\langle W, \mu\rangle$.
4. **Odd-Step Logarithmic Product Upper Bound & Explicit Scope Boundary**:
   Along any cycle-free excursion above odd $x_0 \ge 3$ visiting $k \ge 1$ odd steps $x_{j_0} = x_0 < x_{j_1}, \dots, x_{j_{k-1}}$ (every subsequent odd iterate satisfies $3 \nmid x_{j_r}$, forcing sorted odd values $y_{(r)} \ge x_0 + 3r - 2$ for $r \ge 1$), multiplicative carry inflation satisfies:

   $$\ln \prod_{\text{odd } j} \left(1 + \frac{1}{3 x_j}\right) \;\le\; \frac{1}{3 x_0} + \frac{1}{9}\ln\frac{x_0 + 3k - 5}{x_0 - 2} \qquad (x_0 \ge 3,\; k \ge 1).$$

   **Scope Guard**: Both the All-Splits Return Equation and the odd-step logarithmic bound hold unconditionally, and exhaustive verification for $m \le 28$ gives `canary = {cycle}` (isolating only the `{1, 2}` cycle at $m = 2$); asymptotic uniform closure across $m \to \infty$ remains open.

### Can the whole recover when each offset acted?

Let $L\ge1$. At odd occurrences use $(3x+q_t)/2$ with signed odd offsets indexed from zero. At even occurrences halve. Each parity word occurs on exactly one start class modulo $2^L$, since successive parity choices split the current stride with odd terminal multiplier. Write

$$
C(w)=\sum_{j:w_j=1}2^j q_j 3^{\sum_{i>j}w_i}.
$$

The total over all words is $4^{L-1}\sum_j q_j$. Each term has $2^j$ prefixes, the factor $2^j$ and suffix weight $4^{L-1-j}$. This total forgets order. Keep instead the difference $B_t$ of the torque sums on the odd and even halves at time $t$. Then

$$
2B_t=4^{L-1}\left(2q_t+\sum_{j<t}q_j\right).
$$

Indeed later terms cancel across the free prefix bit, the current term occurs only on the odd side, and earlier terms replace one suffix sum $3+1$ by $3-1$. Recover each offset in time order by subtracting the already recovered prefix contribution. Even the final contrast is redundant given the total and the first $L-1$ contrasts. Fewer than $L$ rational linear readings cannot suffice on unrestricted odd schedules. Clear denominators in a nonzero rational kernel vector and double it to move between distinct odd schedules with identical readings.

For $(1,1,5,1)$ and $(5,1,1,1)$ both totals are 512, yet the first contrasts are 64 and 320. [Follow the two actual histories](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#can-the-same-return-move-in-opposite-directions-at-the-same-time).

### Each reading from all the others

Write $T$ for the total and $P_t=4^{L-1}\sum_{j<t}q_j$. Then $P_0=0$, $P_L=T$ and $2B_t=2P_{t+1}-P_t$. Multiplying by $2^t$ and summing gives

$$
2^{L-1}T=\sum_{t=0}^{L-1}2^t B_t .
$$

Every coefficient is nonzero. Remove **any** one of these $L+1$ readings. The others reconstruct it, then the triangular equations recover the schedule. Remove any two and the rational kernel argument above produces distinct odd schedules. The relation is unique up to scale because the contrasts already have rank $L$.

The two schedules above give contrasts $(64,96,384,288)$ and $(320,224,256,288)$. Their totals agree, and even the last contrast agrees. The changes $256,128,-128,0$ cancel only after their respective times contribute weights $1,2,4,8$. At time two, for example, $4B_2=8T-B_0-2B_1-8B_3$. The [two native paths](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#can-the-same-return-move-in-opposite-directions-at-the-same-time) exhibit the transition that the total hides. Each contrast uses the whole family of words. One trajectory alone does not supply it.

### Small-$L$ Exact Verification Table (`L = 1, 2, 3, 4`)

| Length $L$ | $2^L$ Words | Binary Scale $W = 2^L$ | Gain Sum $\sum 3^{\mathrm{wt}} = 4^L$ | Net Mass $\sum \mu$ (`+ / -` runs) | Pure Torque $\sum C = L \cdot 4^{L-1}$ | Exact Cycle Equipoise Runs ($\Delta = u - v = 0 \iff C = \mu u$) |
|---:|---:|---:|---:|---|---|---|
| `1` | `2` | `2` | `4` | **`0`** (`+1 / -1`) | **`1`** (`1 * 4^0`) | `0` (`u=v=0, C=0, mu=1`) |
| `2` | `4` | `4` | `16` | **`0`** (`+3 / -1`) | **`8`** (`2 * 4^1`) | `00` (`u=v=0, C=0, mu=3`); `01` (`u=v=2, C=2, mu=1`); `10` (`u=v=1, C=1, mu=1`) |
| `3` | `8` | `8` | `64` | **`0`** (`+4 / -4`) | **`48`** (`3 * 4^2`) | `000` (`u=v=0, C=0, mu=7`) |
| `4` | `16` | `16` | `256` | **`0`** (`+11 / -5`) | **`256`** (`4 * 4^3`) | `0000` (`u=v=0, C=0, mu=15`); `0101` (`u=v=2, C=14, mu=7`); `1010` (`u=v=1, C=7, mu=7`) |

## 5. Scale-Symmetric Count Form, Dual-Face Bends, Calibrated H-Field Convolutions & Lifted Nines-Complement

Seven exact structural laws—together with the lifted 5-tuple nines-complement involution and Markov flux split—characterize scale symmetry, dual-face coupling, staircase bounds, and $H$-field convolutions across binary/ternary levers:

1. **Scale-Symmetric Count Form & Rung Decrement Distribution**:
   For every run $(W, M, C)$ of mass $\mu = W - M$ (either sign) and every start $x_0$ realizing the run to $x_L$, step displacement $\Delta = x_0 - x_L$ takes the identical floor-difference form on both the binary input scale $W$ and the ternary output scale $M$:

   $$\Delta = \left\lfloor \frac{\mu x_0}{W} \right\rfloor - \left\lfloor \frac{C}{W} \right\rfloor = \left\lfloor \frac{\mu x_L}{M} \right\rfloor - \left\lfloor \frac{C}{M} \right\rfloor, \qquad \Delta \equiv -C \cdot W^{-1} \pmod{\mu}, \qquad u = \left\lfloor \frac{W v}{M} \right\rfloor - \left\lfloor \frac{C}{M} \right\rfloor.$$

   Descents in a parity class are arithmetic-progression aliases spaced by $\mu$. Because $C$ is odd and $W = 2^m$ is even on every non-empty odd-starting run, floor decrement $d_W = \lfloor C/W \rfloor < k/3$ and ceiling rung count $c_{\mathrm{rung}} = \lceil C/W \rceil = d_W + 1$ bound any non-descending least start within $\lceil C/W \rceil$ treads of length $W/\mu$ above zero. Collectively across all first crossings, $d_W = \lfloor C/W \rfloor$ distributes at $m = 16$ (`476` crossings) as **`{0: 20, 1: 438, 2: 18}`** and at $m = 27$ (`312,455` crossings) as **`{0: 281, 1: 154199, 2: 146915, 3: 11059, 4: 1}`**.
2. **Shared Mass Across Positive and Negative Faces ($\Delta + \bar{\Delta} = \mu$)**:
   Under 2-adic / width-wall complementation $\bar{u} = W - 1 - u$, $\bar{v} = M - 1 - v$, $\bar{\Delta} = \bar{u} - \bar{v}$, and $Z = C + \mu = M\bar{u} - W\bar{v}$, the positive face $x$ and negative face ${\sim}x = -1 - x$ share $\mu$ while flipping offset sign:

   $$\Delta + \bar{\Delta} = \mu, \qquad W \Delta = \mu u - C \;\text{ (offset subtracts)}, \qquad W \bar{\Delta} = \mu \bar{u} + Z \;\text{ (offset adds)}.$$

   Consequently $\bar{\Delta} > 0$ holds **unconditionally** on every positive-mass run ($\mu > 0$, since $\mu \bar{u} \ge 0$ and $Z = C + \mu > 0$), isolating all positive-side non-descent pressure inside $-C$.
3. **Dual-Face Bend Ratios ($P$ on Odd Steps vs. $\bar{P}$ on Even Steps)**:
   Along a trajectory $x_0, \dots, x_L$ and its complement ${\sim}x_j = -1 - x_j$, $x$ is exact on even steps and bends upward on odd steps, whereas ${\sim}x$ is exact on odd steps and bends downward on even steps:

   $$P = \prod_{\text{odd } j}\left(1 + \frac{1}{3 x_j}\right), \quad \bar{P} = \prod_{\text{even } j}\left(1 - \frac{1}{{\sim}x_j}\right), \quad W x_L = M x_0 P, \quad W({\sim}x_L) = M({\sim}x_0)\bar{P}, \quad C = M x_0(P - 1).$$

   Barycenter ratio $c/x_0 = (P - 1)/(W/M - 1)$ exceeds $1$ iff $W x_0 \le M x_0 P$, forcing $(2^m / 3^k)^9 \le \mathrm{e}^{3/x_0}(x_0 + 3k - 5)/(x_0 - 2)$ at any failing start $x_0 \ge 3$.
4. **Negative-Face Staircase Bound & Six Exact Records**:
   Reading any negative cycle of length $L$ and $k$ odd steps from its member of least complement $w = {\sim}x_{\max} \ge 0$ yields the parameter-free staircase bound:

   $$w \;\le\; \frac{S(L + 1, k)}{3^k - 2^L} - 1, \qquad S(m, k) = \sum_{i=0}^{k-1} 2^{\min(\lfloor i\log_2 3\rfloor,\; m - 1 - k + i)}\,3^{k - 1 - i}.$$

   This bound is **tight** at $-1$ (`(L, floor) = (1, 0)`) and at $\{-5, -7, -10\}$ (`(3, 4)`), with cumulative integer floor records across $1 \le L < 580$ equal to **`(1, 0), (3, 4), (11, 26), (19, 218), (84, 6142), (569, 81062)`**.
5. **Count-vs.-Size Criterion ($(a + 2)k^2 > 2 x_0$)**:
   Let $a$ denote the next continued-fraction partial quotient of $\log_2 3$ when $m/k$ is a convergent (and $a = 1$ otherwise). First-crossing non-descent requires $(a + 2)k^2 > 2 x_0$: this inequality fails at only **`27`** small starts $x_0 \le 2{,}111$ (every one of which descends) and holds without exception from $2{,}112$ through $2^{40}$, where the maximum odd-step count observed at first crossing is **`347`** ($m \le 550$) versus **`856,158`** permitted by $(a + 2)k^2 > 2 x_0$. Its all-times companion $(a + 2)k^2 > 2 y$ ($y$ least prior iterate) records `593` returns across $3 \le x_0 \le 4{,}614$ (`0` at first crossings) and `0` across $4{,}615 \le x_0 < 2^{30}$.
6. **Whole/Sub Tree Return ($r = 1 s$)**:
   Prepending an initial odd step to $s$ (`r = 1 s`, $W_r = 2 W_s$, $M_r = 3 M_s$) steps canonical start $u_r$ to $T(u_r) = u_s + W_s \xi$ with ternary carry $\xi \in \{0, 1, 2\}$, locking child and parent displacements via:

   $$3 \Delta_r \;=\; 3 \Delta_s - (u_s + 1) + \xi \mu_r \qquad (\xi \in \{0, 1, 2\}).$$

   Verified across all `789` first crossings for $3 \le m \le 16$ (and equipartitioned across all `81,118` crossings for $m \le 24$ as `{0: 27,047, 1: 27,018, 2: 27,053}`).
7. **Calibrated $H$-Field Convolutions & Verification Frontier**:
   Writing $\delta_k = \mathrm{arrival}_k \bmod 2$ ($\delta_0 = 0$) for prefix-iterate arrival parity before step $k$, canonical start bits satisfy pointwise balance $\mathrm{bits}(u)_k \oplus r_k \oplus \delta_k = 0$, closing every linear `[8,4,4]` parity check $H(\mathrm{bits}(u)) \oplus H(r) \oplus H(\delta) = 0$. At $m = 8$ ($k = 5$), puncturing the horizon seat ($r_7 = 0$) leaves the `5/2` partition whose **`7`** first crossings hit nonzero 3-bit horizon-relative addresses **`1..7` once each**. At $m = 16$ ($k = 10$), the **`476`** first crossings factor at the midpoint into exact Cartesian products $6 \mid 4$ (`12 x 23 = 276`), $7 \mid 3$ (`6 x 30 = 180`), and $8 \mid 2$ (`1 x 20 = 20`, `276 + 180 + 20 = 476`), so combined `[8,4,4]` address counts equal the exact XOR-convolution of half-run label histograms; at $m = 21$ (`8,045` crossings), arrival parity has collective algebraic degree `> 3` in record places and start digits (`> 2` in odd-step slack bits). Computationally, $\sigma = \tau$ holds for every $\tau \le 17{,}087{,}914$ ($\lvert x\rvert \le 2^{40}$), and all cycles in $\mathbb{Z}$ of length $\le 6{,}820{,}118$ are the **`5` known cycles** ($\{0\}$, $\{-1\}$, $\{1, 2\}$, $\{-5, -7, -10\}$, and the 11-cycle of $-17$).
8. **Lifted 5-Tuple Nines-Complement Involution (`999,999` Carry Inverse) & Markov Flux Split**:
   On the period-6 decimal quotient deck ($B = 10^6 - 1 = 999{,}999$, digit sum $\sum_{j=0}^5 A_j = 27$) coupled by cyclic carry coboundary $U_j = A_j + 10 c_j - c_{(j+1)\bmod 6}$, naive scalar reflection $U_j \mapsto 27 - U_j$ fails on digits alone because carry transport couples adjacent seats. Lifting to the 5-tuple $(S, U, A, c, z)$ yields an exact involution ($J^2 = \mathrm{id}$) paired with an integer-exact carry coboundary inverse:

   $$J(S, U, A, c, z) = (\Omega \setminus S,\; 27 - U,\; 9 - A,\; 2 - c,\; 1 - z), \qquad c_j = \frac{1}{999999}\sum_{k=0}^5 10^{5-k}\bigl(U_{(j+k)\bmod 6} - A_{(j+k)\bmod 6}\bigr).$$

   On any stationary or driven transition flux matrix $J_{\mathrm{flux}}$, the companion **Markov Flux Split** $J_{\mathrm{flux}} = \frac{1}{2}(J_{\mathrm{flux}} + J_{\mathrm{flux}}^T) + \frac{1}{2}(J_{\mathrm{flux}} - J_{\mathrm{flux}}^T)$ orthogonally separates reversible two-way edge traffic from divergence-free steady-state cycle circulation.
   - **Evaluation Precedence (`evaluation order`) & Minimal Interface (`minimal interface`)**: Multiply $x_0$ by $\mu$ **first** before taking $\lfloor \mu x_0 / W \rfloor - \lfloor C / W \rfloor$ (taking $\lfloor x_0 / W \rfloor$ first drops sub-scale lever drift $\lfloor \mu u / W \rfloor - \lfloor C / W \rfloor$); and reconstruct cyclic carries $c_j$ via the `999,999` coboundary inverse **first** before applying nines-complement reflection $J$ (omitting $c \mapsto 2 - c$ breaks $U_j = A_j + 10 c_j - c_{j+1}$ by $9(2 - c_j)$). Across $r = 1 s$, the single ternary carry $\xi \in \{0, 1, 2\}$ is the minimal lossless tree-return pin.

## 6. Ambiguity Resolution, Null-Place Structure & Boundary Conditions

- **Distinguishability Partition (`interaction_constitution:passive_storage_balance`, $|K| = 25$)**: Evaluating Observation 1 at anchor `(-2, -1)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 8 - 1 = 7$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 17$ states ($M(x) = 24$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -9$ across $[-23, -9]$):

$$U(x; a) + E(x; a) = 7 + 17 = 24 = M(x), \qquad \frac{7}{24} + \frac{17}{24} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`)**. At `(-2, -1)` the counts agreeing on both, 1 alone, 2 alone and neither are `(1, 7, 0, 17)` out of `|K| = 25`, with `U_2(x) = 0` (agreement on 2 implies agreement on 1 here), `U_min = 0 < U_max = 7` (the implication from 1 to 2 holds elsewhere). On this grid the energies 0, 1/2, 1, 2, 5/2 and 4 have multiplicities 1, 4, 4, 4, 8 and 4. Only the minimum occurs once. At zero energy rate, p vanishes but acceleration −q can have either sign. One XOR of present disagreement patterns is missing (`xor_gap = 1`).
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Agreement on 2 implies agreement on 1 throughout. Agreement on 1 permits different values of 2 somewhere in this table. Out of `150` marginal output combinations, only `25` occur on valid states, leaving **`|N(R)| = 125` impossible joint pairs** (for instance `(5/2, ((-2, 4), -4, -2)), (5/2, ((0, 2), 0, 0))`).
- **Shared occurrence**: Of `150` combinations of energy and detailed record, `25` occur and `125` are excluded. At energy 5/2 all eight sign and position choices for magnitudes 1 and 2 occur. With energy available, three further bits suffice at fixed width and two cannot suffice. Use the signs of q and p (zero counts as nonnegative) and whether the magnitude of q exceeds that of p. At each energy in this grid the unordered magnitudes are unique.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:passive_storage_balance` (explicit operator annihilator in Section 2).
- **Change of description**: The velocity vector alone distinguishes all 25 states. For components (v,w) the state is (−v−w,v). With energy, its rate and p alone, opposite nonzero values of q remain possible.
- **Additional Domain Note**: Across all $2^L$ parity runs of length $L$, lever masses sum to zero ($\sum_v \mu(v) = 4^L - (1+3)^L = 0$) while net torque is strictly positive ($\sum_v C(v) = L \cdot 4^{L-1} > 0$). Scale-symmetric floor differences $\Delta = \lfloor \mu x_0/W\rfloor - \lfloor C/W\rfloor = \lfloor \mu x_L/M\rfloor - \lfloor C/M\rfloor$, dual-face conservation $\Delta + \bar{\Delta} = \mu$ ($\bar{\Delta} > 0$ for $\mu > 0$), Whole/Sub return $3\Delta_r = 3\Delta_s - (u_s+1) + \xi\mu_r$, calibrated $H$-field convolutions $\mathrm{bits}(u)_k \oplus r_k \oplus \delta_k = 0$, the lifted 5-tuple nines-complement involution $J(S, U, A, c, z) = (\Omega\setminus S, 27-U, 9-A, 2-c, 1-z)$, **Asymmetric Operator Equipoise** ($L_{\mathrm{att}} = G + B_{\mathrm{esc}}$ vs. $L_{\mathrm{can}} = G - B_{\mathrm{esc}}$ having unequal opposed boundary faces $\Xi_{\mathrm{att}} \ne \Xi_{\mathrm{can}}$ yet identical net displacement $L_{\mathrm{att}}^{-1}\Xi_{\mathrm{att}} = L_{\mathrm{can}}^{-1}\Xi_{\mathrm{can}} = W - C$), and **apposed remainders** $V(x) + V_{\mathrm{app}}(x) = \lfloor bx/m\rfloor + \lfloor((m-b)x+m-1)/m\rfloor = x$ ($r + r_{\mathrm{app}} = m - 1$) hold unconditionally ($\sigma = \tau$ verified through $\tau \le 17{,}087{,}914$ and cycles in $\mathbb{Z}$ of length $\le 6{,}820{,}118$ equal to the `5` known cycles; asymptotic closure open).
- **Verified Equation Domains**:
  - **`interaction_constitution:passive_storage_balance`** (`|K| = 25`, attained output pairs `|A(R)| = 25`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 6 x 25 = 150`, **impossible joint pairs `|N(R)| = 125`**): `|H(p)| in [1, 8]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 7]`, span `M in [24, 24]`, contrast `D in [-23, -9]`. Anchor `(-2, -1)` -> `Obs 1 = 5/2`, `Obs 2 = ((-1, 3), -1, -1)` (`|H(p)|=8`, `E=17`, `|H(Omega)|=1`, `U=7`, `M=24`, `D=-9`).
  - **`magnetic:section_independent_calibration`** (`|K| = 32`, attained output pairs `|A(R)| = 32`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 16 x 32 = 512`, **impossible joint pairs `|N(R)| = 480`**): `|H(p)| in [2, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [1, 1]`, span `M in [31, 31]`, contrast `D in [-28, -28]`. Anchor `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` -> `Obs 1 = (2, -10/3, -4/3, -2, -4, 0, 21)`, `Obs 2 = ((1, -5/2, -1, -1, -2, 0, 21/2), (1, -5/6, -1/3, -1, -2, 0, 21/2))` (`|H(p)|=2`, `E=30`, `|H(Omega)|=1`, `U=1`, `M=31`, `D=-28`).
  - **`interaction_constitution:linear_elimination`** (`|K| = 25`, attained output pairs `|A(R)| = 25`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 9 x 25 = 225`, **impossible joint pairs `|N(R)| = 200`**): `|H(p)| in [1, 5]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 4]`, span `M in [24, 24]`, contrast `D in [-23, -15]`. Anchor `(-2, 2)` -> `Obs 1 = 0`, `Obs 2 = (-2, 2)` (`|H(p)|=5`, `E=20`, `|H(Omega)|=1`, `U=4`, `M=24`, `D=-15`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`CONCEPT-EQUIPOISE`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 17` excluded (distinct from 7-bit complement `0x7F ^ 0x45 = 0x3A` = `':'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 7` unresolved (`U in [0, 7]`, `U + E = 24 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 125$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Joint agreement** | All occurrences with the same recorded values $H(x; \Omega)$ | Every joint record occurs once. |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 25 \hookrightarrow K'$; 12-bit vector `0xF7B` (`1024/4096` closures, key `A1_PRINTABLE_MIRROR`, `A8_OBS2_DETERMINES_OBS1`, `A9_CODEWORD_743_UNION`, `A11_STAIRCASE_OR_SLICE_INVARIANT`; attribute `A2_EVEN_PARITY_INDEX` is `0` here and `1` at [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md)) |

## 7. Related Dossiers, Sequence Bridges & Self-Check Verification

- **Atlas & Master Index**: [`CONCEPTS/00_SCENE_AND_INDEX_ATLAS.md`](00_SCENE_AND_INDEX_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: equality (`=`), kernel pair `Eq`, complementary projectors $P + Q = I$, graph Laplacian $L = B W B^T$, `[8,4,4]`/`[7,4,3]` codes, and `{3, 6, 9}` wall cuts
- **Typed Greek Operations**: `Delta` (zero-sum cycle difference `(b-a, c-b, a-c)`), `Theta_total` (total sum $d = \sum y(h)$ subtracted in $E(h) = m y(h) - d$), `kappa` & `epsilon` (`[8,4,4]` $f = C_r \oplus \nabla_r f$), `chi` (signed balance $D(h) = 0$)
- **Latin & Companion Roles**: [`DIGIT-3`](../NUMERALS/NUM_03_THREE_FIRST_GAP_AND_FANO_TRIAD_DOSSIER.md), [`DIGIT-6`](../NUMERALS/NUM_06_SIX_REPTEND_PERIOD_AND_SECOND_GAP_DOSSIER.md), [`DIGIT-9`](../NUMERALS/NUM_09_NINE_DECIMAL_WALL_AND_SEAM_COMPLEMENT_DOSSIER.md) (`{3, 6, 9}` cuts $\leftrightarrow$ `'L', 'I', 'F'` under `0x7F ^ c`), [`OP-COMMA`](../OPERATORS/OP_11_COMMA_TUPLE_JOIN_DOSSIER.md) (`,`), [`OP-PAREN`](../OPERATORS/OP_01_PAREN_ENCLOSURE_DOSSIER.md) (`()` / `)(`), [`LAT-E`](../FIELDS/08_PHYSICS/LAT_E_DOSSIER.md) (`'E' ^ ':' = 0x7F`), [`LAT-B`](../FIELDS/02_LOGIC_AND_COMPOSITION/LAT_B_DOSSIER.md) (`'B' ^ '=' = 0x7F`), [`LAT-P`](../FIELDS/03_ARITHMETIC/LAT_P_DOSSIER.md) (`'P' ^ '/' = 0x7F`), [`CONCEPT-SCENE`](SCENE_DOSSIER.md) (`//s`)
- **Verified Equation Domains**: `interaction_constitution:passive_storage_balance`, `magnetic:section_independent_calibration`, `interaction_constitution:linear_elimination`
- **Primary Integer & Combinatorial Invariants**: Signed balance profile $D(h)$ (`0` at equilibrium), extended `[8,4,4]` & `[7,4,3]` Hamming weight enumerators, multiples of three $3n$ (`{3, 6, 9, ...}` layer cuts), cyclic period-6 reptend digits of $1/7 = 0.\overline{142857}$, and unit conservation sequence $1, 1, 1, \dots$
- **Complementary & Kernel Invariants**: Integers coprime to $3$ ($1, 2, 4, 5, 7, 8, \dots$ — the 7 attained `[7,4,3]` positions $V$ between `{3, 6, 9}`), non-zero remainder displacement $r' - r$ under moving bound, and nonlinear Boolean function count $2^{2^n} - 2^{n+1}$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `(-2, -1)` in `interaction_constitution:passive_storage_balance` ($|K| = 25$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 8$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Joint constraints**: Which agreements force others across `interaction_constitution:passive_storage_balance`? How many combinations of the separate values never occur together?
3. **Coordinate Law & 7-Bit Mirror Guard (`CONCEPT-EQUIPOISE`)**: What observable $O(\text{role}; x)$ and variation law does `CONCEPT-EQUIPOISE` evaluate on `interaction_constitution:passive_storage_balance`, and how does its 7-bit mirror `0x7F ^ 0x45` differ from carrier exclusion?
4. **Zero-Net-Mass Affine Run Couple & Cycle Equipoise**: Across all $2^L$ parity runs $v \in \{0, 1\}^L$, why does $\sum_v \mu(v) = 0$ hold alongside $\sum_v C(v) = L \cdot 4^{L-1}$, and when does a single run achieve exact cycle equipoise $\Delta = u - v = 0$?
5. **Scale-Symmetric Count Form, Dual Faces & Lifted 5-Tuple Nines-Complement**: Why does $\bar{\Delta} > 0$ hold unconditionally whenever $\mu > 0$, and why does nines-complement symmetry on period-6 quotients require lifting $(U, A, c)$ to a 5-tuple?
6. **All-Splits Return Equation, Whole/Sub Tree Step & Calibrated $H$-Field Convolutions**: How does $r = 1 s$ connect $\Delta_r$ to $\Delta_s$, and how do first crossings distribute across `[8,4,4]` at $m = 8$ and $m = 16$?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 8 - 1 = 7$ and $E(x; a) = |K| - |H(p)| = 25 - 8 = 17$, with $7 + 17 = 24 = M(x)$ (`7/24 + 17/24 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 150$ marginal grid combinations, $|A(R)| = 25$ occur, leaving **$|N(R)| = 125$** impossible joint output pairs.
- **Answer 3**: `CONCEPT-EQUIPOISE` evaluates `O(EQUIPOISE) = (D(x; J) = 0, Delta = floor(mu*x_0/W) - floor(C/W) = floor(mu*x_L/M) - floor(C/M), J(S,U,A,c,z))` with variation law `Delta + Delta_bar = mu (Delta_bar > 0 for mu > 0), 3*Delta_r = 3*Delta_s - (u_s+1) + xi*mu_r, & 999999 carry inverse`. Its 7-bit ASCII mirror is `0x7F ^ 0x45 = 0x3A` (`58` = `':'`, `69 + 58 = 127`, bit weight `3 + 4 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 17`) depends strictly on the declared domain $K$.
- **Answer 4**: Summing $\mu(v) = 2^L - 3^{\mathrm{wt}(v)}$ over all $2^L$ binary words gives $\sum_{k=0}^L \binom{L}{k}(2^L - 3^k) = 4^L - (1 + 3)^L = 0$, while summing carry torques gives $\sum_v C(v) = L \cdot 4^{L-1}$ (for $L = 1, 2, 3, 4$: `1, 8, 48, 256`). By the Three-Rulers Identity $C = W v - M u = \mu u - W \Delta$, since $W = 2^L > 0$, a run achieves $\Delta = u - v = 0$ if and only if $C = \mu u$ (attained at `0` for $L=1$; `00, 01, 10` for $L=2$; `000` for $L=3$; and `0000, 0101, 1010` for $L=4$).
- **Answer 5**: Under $\bar{u} = W - 1 - u$, $\bar{v} = M - 1 - v$, and $Z = C + \mu$, positive and negative faces share $\Delta + \bar{\Delta} = \mu$ with $W\Delta = \mu u - C$ vs. $W\bar{\Delta} = \mu\bar{u} + Z$, so $\mu > 0$ forces $\bar{\Delta} > 0$ unconditionally while $\Delta = \lfloor\mu x_0/W\rfloor - \lfloor C/W\rfloor = \lfloor\mu x_L/M\rfloor - \lfloor C/M\rfloor$. On the period-6 quotient deck $U_j = A_j + 10 c_j - c_{(j+1)\bmod 6}$ ($B = 999{,}999$), naive digit reflection fails unless carries $c_j = \frac{1}{999999}\sum_{k=0}^5 10^{5-k}(U_{j+k} - A_{j+k})$ are reflected simultaneously via $J(S, U, A, c, z) = (\Omega\setminus S, 27-U, 9-A, 2-c, 1-z)$.
- **Answer 6**: For $r = 1 s$, $T(u_r) = u_s + W_s \xi$ ($\xi \in \{0, 1, 2\}$) yields $3\Delta_r = 3\Delta_s - (u_s + 1) + \xi\mu_r$, while interior cuts satisfy $\Delta_r = \Delta_a + \Delta_b + \mu_a \eta + \mu_b \xi$. Pointwise calibration $\mathrm{bits}(u)_k \oplus r_k \oplus \delta_k = 0$ closes $H(\mathrm{bits}(u)) \oplus H(r) \oplus H(\delta) = 0$: at $m = 8$, the `7` crossings hit nonzero 3-bit horizon addresses `1..7` once each; at $m = 16$, the `476` crossings factor at the midpoint into $6 \mid 4$ (`12 x 23 = 276`), $7 \mid 3$ (`6 x 30 = 180`), and $8 \mid 2$ (`1 x 20 = 20`) via exact half-label XOR-convolutions.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Index & Bijection](INDEX_DOSSIER.md) · **[Concepts & Continuum](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [PRCT Cocycle](PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
