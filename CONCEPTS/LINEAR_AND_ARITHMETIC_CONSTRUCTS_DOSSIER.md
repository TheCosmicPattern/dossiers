# `CONCEPT-LINEAR-ARITHMETIC` (`GCD / LCM / ORD / PHI / RAD`) — Arithmetic-Order (gcd, lcm, ord, phi, rad) & Linear-Spectral (det, tr, rank, Laplacian) Atlas

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Concepts & Continuum](README.md)** · ← [Fourier & Walsh](FOURIER_WALSH_TRIG_DOSSIER.md) \| [ISO MathML](MATHML_PRESENTATION_AND_CONTENT_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: The Arithmetic-Order (`gcd, lcm, ord, phi, rad`) & Linear-Spectral (`det, tr, rank, dim, proj, eig, Laplacian`) Construct Atlas

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`CONCEPT-LINEAR-ARITHMETIC`)**: Couples lattice divisibility invariants (`gcd, lcm, ord, phi, tau, rad`) with rank/nullity, unimodular matrix inversion (`H_{16}`, `H^T = Q K`), $K_6$ Hodge cuts/cycles (`5 + 10 = 15`), and Block Schur kernel lifts (`linear_elimination`).
- **Misunderstanding Addressed**: People routinely assume an invertible integer matrix over $\mathbb{Q}$ (`det != 0`) is invertible over $\mathbb{Z}$, or assume potential reconstruction $\hat{p} = \frac{1}{6}D^* f$ on a graph captures the entire flow field.
- **Space Bridged**: Bridges rational/integral saturation torsion (`Sat(im_Z(M)) / im_Z(M)`), $K_6$ Hodge cut-cycle orthogonality (`5 + 10 = 15`), and Block Schur elimination (`ker(B / B_JJ) ~= ker(B)`) into one finite exact-kernel framework.
- **7-Bit Complement & Parity Geometry**: `0x67` ('g') $\oplus \mathtt{0x7F} = \mathtt{0x18}$ (CAN; `103 + 24 = 127`, bit-weights `5 + 2 = 7`) — distinct from carrier exclusion ($E = 20$).
- **Concrete Picture (`CONCEPT-LINEAR-ARITHMETIC` on `linear elimination`)**: Over the rationals `Q`, an invertible integer matrix `M` (`det = 24`) looks bijective, yet over the integers `Z` vectors `(M*v)/p` for `v in ker_{F_p}(M)` land strictly inside `Z^n \ im_Z(M)` — exposing exact 2-torsion and 3-torsion invisible to floating-point linear algebra.
  - **Reason:** Keeping `(M*v)/p` exact over $\mathbb{Z}$ preserves Bockstein torsion at `p = 2, 3` (`det = 24`), and keeping `f - D*p_hat = c` preserves all `10` cycle-circulation dimensions of $K_6$.
  - **Failing Twin:** Inverting `M` in floating-point (`fp64`) erases `Sat(im_Z(M)) / im_Z(M)` torsion, and discarding `f - D*p_hat` erases the 10-dimensional cycle space `ker(D^*)`.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Arithmetic · Logic · Description) |
|---|---|---|
| **`CONCEPT-LINEAR-ARITHMETIC`** | Retains only the scalar sum `z1 + z2`, omitting internal counter-balancing differences `z1 - z2`. | Preserves exact integer saturation torsion (`Bockstein beta_M`), cycle circulation (`f - D*p_hat`), and Schur kernel structure where floating-point SVD loses torsion. |

- **Minimal Executable Witness (`interaction_constitution:linear_elimination`, $|K| = 25$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `(-2, 2)` retains $|H(p)| = 5$ compatible candidates (`1` reference state + **$U = 4$ unresolved aliases**) and leaves **$E = 20$ excluded states** ($U + E = 4 + 20 = 24 = M(x)$), with **$|N(R)| = 200$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 4$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "CONCEPT-LINEAR-ARITHMETIC"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `(-2, 2)` | `0` | `(-2, 2)` | **Reference State** ($x \in H(\Omega; x)$) |
| `(-1, 1)` | `0` | `(-1, 1)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `(-2, -2)` | `-4` | `(-2, -2)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `(-2, -1)` | `-3` | `(-2, -1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`CONCEPT-LINEAR-ARITHMETIC`) |
|---|---|
| **Identifier & Notation** | `CONCEPT-LINEAR-ARITHMETIC` (`GCD / LCM / ORD / PHI / RAD`) — **The Arithmetic-Order (`gcd, lcm, ord, phi, rad`)** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x67` (`103`, `0b1100111`, 4-bit codeword `0001`) $\leftrightarrow$ `0x18` (`24` = `0x18 (CAN)`; `103 + 24 = 127`, bit weight `5 + 2 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:linear_elimination` ($\lvert K \rvert = 25$, $\lvert H(p) \rvert \in [1, 5]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `(-2, 2)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(z1, z2) in {-2..2}^2 (\|K\| = 25), Bockstein torsion (M*v)/p, & matrix H^T = Q*K = S*D*K` \| **Evaluation**: `O(LIN_ARITH; M, v) = (im_Z(M), Sat(im_Z(M)) / im_Z(M), Schur det(C)*det(A - B*C^(-1)*B^T))` \| **Difference**: `Fano star matrix det(L_fano) = 24 = 2^3 * 3 carries nontrivial integral Bockstein torsion at both p=2 and p=3` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | **For `(gcd, lcm)`**: $q_{\gcd}(a, b) = \gcd(a, b) = \prod_p p^{\min(\nu_p(a), \nu_p(b))}$ and $q_{\mathrm{lcm}}(a, b) = \mathrm{lcm}(a, b) = \prod_p p^{\max(\nu_p(a), \nu_p(b))}$. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | **For `gcd(a, b) = d`**: Diagonal section $s(d) = (d, d)$ (coprime reduced pair $(a/d, b/d) = (1, 1)$). |
| **Kernel Residual ($\ker(q; s)$)** | **For `gcd(a, b)`**: The coprime reduced pair $(a/d, b/d)$ and Bézout witnesses $(u, v)$ with $u a + v b = d$. |
| **Annihilator ($C \cdot E = 0$) & Closure** | **Rank-Nullity Law**: $\dim V = \mathrm{rank}(C) + \mathrm{nullity}(C)$, annihilating $\ker(C) = \mathrm{im}(B)$ of dimension $\mathrm{nullity}(C)$ and embedding $\mathrm{im}(C) \cong V / \ker(C)$. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=4$, excluded $E=20$, $U+E=24$, forbidden joint pairs $\lvert N(R) \rvert = 200$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Greatest common divisor $\gcd(n, k)$, prefix least common multiple $\mathrm{lcm}(1, \dots, n)$, Euler totient $\varphi(n)$, squarefree radical $\mathrm{rad}(n) = \prod_{p \mid n} p$, distinct and total prime-factor counts $(\omega(n), \Omega(n))$ \| **Complementary**: Euler cototient $n - \varphi(n)$ counting non-units $\gcd(k, n) > 1$, prime-exponent multiplicity excess $\Omega(n) - \omega(n)$, powerful cofactor $n / \mathrm{rad}(n)$ annihilated by $\mathrm{rad}$ \| `python3 methodologies/implicative_math_engine.py --lookup "CONCEPT-LINEAR-ARITHMETIC"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `g` (`U+0067` = 103 = `0x67`, 7-bit `0b1100111`, `[7,4,3]` codeword `0x66`, syndrome `1`, leader `0x01`, 7-bit complement `0x7F ^ 0x67 = 0x18` = `0x18 (CAN)`); `d` (`U+0064` = 100 = `0x64`, 7-bit `0b1100100`, `[7,4,3]` codeword `0x66`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x64 = 0x1B` = `0x1B (ESC)`); `t` (`U+0074` = 116 = `0x74`, 7-bit `0b1110100`, `[7,4,3]` codeword `0x34`, syndrome `7`, leader `0x40`, 7-bit complement `0x7F ^ 0x74 = 0x0B` = `0x0B (VT)`); `P` (`U+0050` = 80 = `0x50`, 7-bit `0b1010000`, `[7,4,3]` codeword `0x52`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x50 = 0x2F` = `'/'`)

### Domain & Projection Structure

- **Full Domain ($K$)**: Covers the core **arithmetic-order and linear-spectral families**: 
  1. **Arithmetic-Order Functions**: `gcd(a,b)`, `lcm(a,b)`, multiplicative order `ord_m(a)`, Euler totient `phi(n)` (`greek_operation_rows('Phi')` $|K|=34$ & `'phi'` $|K|=72$), divisor count `tau(n)` ($|K|=24$), prime-support counts `omega(n)` / `Omega(n)` (`greek_operation_rows('omega')`, $|K|=24$, $n \in \{1..24\}$, returning `(len(support), prime_support(n))`), and squarefree radical $\mathrm{rad}(n) = \prod_{p \mid n} p$; 
  2. **Linear-Spectral & Graph-Homological Operators**: `rank(A)` & `nullity(A)` ($\mathrm{rank}(A) + \mathrm{nullity}(A) = \dim V$), `det(A)` ($|\det T_m| = 2^{m-1}$ in `signed_matrix(m)`), `tr(A)`, complementary projectors $P + Q = I$, eigenpairs $(\lambda, v)$, and graph Laplacian $L = D - A = B B^T$ with boundary $\partial_1$ and coboundary $d_0 = \partial_1^T$ (`cycle_flux_return`, $|K|=27$).
- **Forward Projection ($q : K \twoheadrightarrow I_p$)**: 1. **For `(gcd, lcm)`**: $q_{\gcd}(a, b) = \gcd(a, b) = \prod_p p^{\min(\nu_p(a), \nu_p(b))}$ and $q_{\mathrm{lcm}}(a, b) = \mathrm{lcm}(a, b) = \prod_p p^{\max(\nu_p(a), \nu_p(b))}$. 2. **For `(det, tr, rank)`**: Scalar invariants $\det(A) = \prod \lambda_i$, $\mathrm{tr}(A) = \sum \lambda_i$, $\mathrm{rank}(A) = \dim(\mathrm{im}\,A)$. 3. **For Graph Coboundary / Cycle Flux (`cycle_flux_return`, $|K|=27$)**: Loop circulation sum $f_{12} + f_{23} + f_{31}$ (`primary_reading`).
- **Right-Inverse Section ($s : I_p \hookrightarrow K$)**: 1. **For `gcd(a, b) = d`**: Diagonal section $s(d) = (d, d)$ (coprime reduced pair $(a/d, b/d) = (1, 1)$). 2. **For `rad(n)`**: Squarefree inclusion section $r \mapsto r$ ($\mathrm{rad}(r) = r \iff \mu(r) \ne 0$). 3. **For `det` & `tr`**: Companion/diagonal matrix section with prescribed characteristic polynomial.
- **Kernel Residual ($\ker(q; s)$)**: 1. **For `gcd(a, b)`**: The coprime reduced pair $(a/d, b/d)$ and Bézout witnesses $(u, v)$ with $u a + v b = d$. 2. **For `rad(n)` and `omega(n)`**: The prime exponent excess vector $(\nu_p(n) - 1)_{p \mid n}$ summing to $\Omega(n) - \omega(n)$. 3. **For `det(A)` and `tr(A)`**: Similarity gauge $S A S^{-1}$, nilpotent Jordan blocks ($\mathrm{tr}(N) = \det(N) = 0$ even when $N \ne 0$), and eigenbasis. 4. **For `Laplacian` $L = B B^T$ (`cycle_flux_return`, $|K|=27$)**: Constant potential kernel $\ker(d_0)$ on connected components and cycle space $\ker(\partial_1)$.

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

1. **Min/Max Valuation Duality of `gcd` and `lcm`**: At every prime $p$, $\min(u, v) + \max(u, v) = u + v$ and $\max(u, v) - \min(u, v) = |u - v|$, yielding:

   $$\gcd(a, b) \cdot \mathrm{lcm}(a, b) = a \cdot b, \qquad \frac{\mathrm{lcm}(a, b)}{\gcd(a, b)} = \prod_p p^{|\nu_p(a) - \nu_p(b)|}.$$

  2. **Gauss's Totient Partition of `{1..n}` by $\gcd(k, n)$**: Every $x \in \{1, \dots, n\}$ has $g = \gcd(x, n) \mid n$, mapping $x \mapsto x/g \in (\mathbb{Z}/(n/g)\mathbb{Z})^\times$ of size $\varphi(n/g)$, so non-units ($\gcd(x, n) > 1$, cototient $n - \varphi(n)$) partition exactly into the unit groups of proper divisors $d < n$: $\sum_{d \mid n} \varphi(d) = n$. 
  3. **$K_6$ Cut–Cycle Hodge Decomposition (`5 + 10 = 15` Edges) & Cycle-Flux Preservation (`cycle_flux_return` $|K|=27$, `electromagnetic_gauge_transport` $|K|=6$)**: On $K_6$ ($15$ edges), coboundary $D : \mathbb{R}^6 \to \mathbb{R}^{15}$ satisfies $D^* D = 6 I_6 - J_6$, splitting $\mathbb{R}^{15}$ orthogonally into `5` cut-gradient dimensions ($P_{\mathrm{cut}} = \frac{1}{6} D D^*$) and `10` cycle-circulation dimensions ($P_{\mathrm{cyc}} = I_{15} - \frac{1}{6} D D^*$), where **cycle circulation $c \in \ker D^*$ is preserved as $f - D\hat{p} = c$ rather than erased by endpoint potential reconstruction $\hat{p} = \frac{1}{6} D^* f$**. In `cycle_flux_return`, `primary_reading` $f_{12} + f_{23} + f_{31}$ measures loop flux while omitting the 2D potential gauge ($|H(p)| \in [1, 7], U(x; J) \in [0, 6]$), which `further_reading` $(f_{12}, f_{23})$ resolves to singletons ($|H(\Omega)| = 1, U(x; J) = 0$). 
  4. **Universal Block Schur Kernel Isomorphism (`linear_elimination`, $|K|=25$)**: For any partitioned operator $B = \begin{smallmatrix} B_{II} & B_{IJ} \\ B_{JI} & B_{JJ} \end{smallmatrix}$ with invertible $B_{JJ}$, the graph lift $u_I \mapsto (u_I, -B_{JJ}^{-1} B_{JI} u_I)$ isomorphically maps $\ker(B / B_{JJ}) \xrightarrow{\sim} \ker(B)$, whereas singular $B_{JJ}$ requires the generalized Schur relation ($B_{JI} u_I \in \mathrm{im}\,B_{JJ}$ plus $\ker B_{JJ} \cap \ker B_{IJ}$).

### Co-Present Coordinates Across the Shared Scene

1. In `greek_operation_rows('omega')` ($|K(\mathrm{op})|=24$, $n \in \{1..24\}$), `primary_reading` $\omega(n) = \mathrm{len}(\mathrm{support})$ and `further_reading` $\mathrm{prime\_support}(n) = ((p_i, e_i))_{p_i \mid n}$ determine both $\omega(n)$ and $\Omega(n) = \sum e_i$ directly, where $\Omega(n) - \omega(n)$ tells `mu(n)` whether $n$ is squarefree ($\Omega(n) - \omega(n) == 0 \iff \mu(n) \ne 0$). 2. In `signed_matrix(m)`, $|\det T_m| = 2^{m-1} \ne 0$ guarantees exact invertibility over $\mathbb{Z}[1/2]$.

### Involutions, Complements & Annihilators

1. **Complementary Projector Involution**: Every idempotent projector $P^2 = P$ has complementary projector $Q = I - P$ satisfying:

   $$P + Q = I, \qquad P Q = Q P = 0, \qquad (P - Q)^2 = I, \qquad \mathrm{rank}(P) + \mathrm{rank}(Q) = \dim V = \mathrm{tr}(P) + \mathrm{tr}(Q),$$

   so $R = P - Q = 2P - I$ is an involution ($R^2 = I$) with $+1$ eigenspace $\mathrm{im}\,P$ and $-1$ eigenspace $\ker P$. 2. **Totient and Cototient Conservation**: $\varphi(n) + (n - \varphi(n)) = n$ and $\sum_{d \mid n} \varphi(d) = n$.

## 4. K_6 Cut-Cycle Orthogonal Hodge Decomposition (`5 + 10 = 15`) & Universal Block Schur Kernel Isomorphism

Graph coboundary tomography and block Gaussian elimination satisfy two exact boundary-preservation theorems:

1. **$K_6$ Cut–Cycle Hodge Decomposition (`D^* D = 6 I - J`)**: On the complete graph $K_6$ ($\lvert V\rvert = 6$ vertices, $\lvert E\rvert = \binom{6}{2} = 15$ oriented edges), let $D : \mathbb{R}^6 \to \mathbb{R}^{15}$ be the coboundary operator $(D p)_{ij} = p_j - p_i$ ($1 \le i < j \le 6$) with divergence adjoint $D^* : \mathbb{R}^{15} \to \mathbb{R}^6$. Then:

   $$D^* D = 6 I_6 - J_6, \qquad (D D^*)^2 = 6(D D^*), \qquad P_{\mathrm{cut}} = \frac{1}{6} D D^*, \qquad P_{\mathrm{cyc}} = I_{15} - \frac{1}{6} D D^*,$$

   splitting $\mathbb{R}^{15} = \mathrm{im}(D) \oplus \ker(D^*)$ orthogonally into **`5` cut-gradient dimensions** ($\mathrm{rank}\,P_{\mathrm{cut}} = 6 - 1 = 5$) and **`10` cycle-circulation dimensions** ($\mathrm{rank}\,P_{\mathrm{cyc}} = 15 - 5 = 10 = \binom{5}{2}$). Reconstructing the zero-sum vertex potential $\hat{p} = \frac{1}{6} D^* f$ extracts the exact gradient part $D\hat{p} = P_{\mathrm{cut}} f$ while **preserving cycle circulation $c = P_{\mathrm{cyc}} f \in \ker(D^*)$ intact as the residual $f - D\hat{p} = c$ rather than erasing it**.
2. **Universal Block Schur Kernel Isomorphism (`u_i -> (u_i, -B_JJ^{-1} B_Ji u_i)`)**: Partitioning any linear system $B u = 0$ onto Retained Boundary $I$ and Eliminated Interior $J$ as $B = \begin{pmatrix} B_{II} & B_{IJ} \\ B_{JI} & B_{JJ} \end{pmatrix}$:
   - **Invertible $B_{JJ}$**: Eliminating $u_J = -B_{JJ}^{-1} B_{JI} u_I$ yields the Schur complement $B / B_{JJ} = B_{II} - B_{IJ} B_{JJ}^{-1} B_{JI}$, and the section $u_I \mapsto (u_I,\; -B_{JJ}^{-1} B_{JI} u_I)$ is an **exact linear isomorphism** $\ker(B / B_{JJ}) \xrightarrow{\sim} \ker(B)$ ($\dim \ker B = \dim \ker(B / B_{JJ})$).
   - **Scope Guard (Singular $B_{JJ}$)**: When $B_{JJ}$ is **singular** ($\ker B_{JJ} \ne \{0\}$), $B_{JJ}^{-1}$ does not exist; exact kernel equivalence requires the **generalized Schur compatibility relation** $\{(u_I, u_J) : B_{JI} u_I \in \mathrm{im}(B_{JJ}),\; B_{JJ} u_J = -B_{JI} u_I,\; B_{II} u_I + B_{IJ} u_J = 0\}$, retaining both the range constraint $B_{JI} u_I \in \mathrm{im}(B_{JJ})$ and the unpinned interior fiber $\ker(B_{JJ}) \cap \ker(B_{IJ})$.

| Subspace / Elimination Regime | Defining Equation | Exact Rank / Dimension | Retained Fiber or Scope Guard |
|---|---|---|---|
| **$K_6$ Cut-Gradient Space** $\mathrm{im}(D)$ | $P_{\mathrm{cut}} = \frac{1}{6} D D^*$, $D^* D = 6 I_6 - J_6$ | `5` ($\lvert V\rvert - 1 = 6 - 1$) | Gauge kernel $\ker(D) = \mathrm{span}(\mathbf{1}_6)$ (`dim 1`) |
| **$K_6$ Cycle-Circulation Space** $\ker(D^*)$ | $P_{\mathrm{cyc}} = I_{15} - \frac{1}{6} D D^*$, $f - D\hat{p} = c$ | `10` ($\binom{6}{2} - 5 = 15 - 5$) | Cycle circulation $c$ is **preserved** as $f - D\hat{p}$, never erased |
| **Invertible Schur Elimination** ($\det B_{JJ} \ne 0$) | $u_I \mapsto (u_I, -B_{JJ}^{-1} B_{JI} u_I)$ | $\dim \ker(B) = \dim \ker(B / B_{JJ})$ | Exact graph isomorphism onto $\ker(B)$ |
| **Singular Interior Block** ($\det B_{JJ} = 0$) | $B_{JI} u_I + B_{JJ} u_J = 0,\; B_{II} u_I + B_{IJ} u_J = 0$ | Generalized Schur relation | Requires $B_{JI} u_I \in \mathrm{im}(B_{JJ})$ and retains $\ker B_{JJ} \cap \ker B_{IJ}$ |

## 5. Petersen `SRG(10, 3, 0, 1)` Spectral Projectors (`1 + 5 + 4 = 10`) & Joint Circulation–Jump Rank

On the 10-vertex Petersen graph $\mathrm{SRG}(10, 3, 0, 1)$ (2-element subsets of $\{1..5\}$ adjacent when disjoint, $A^2 + A - 2 I_{10} = J_{10}$), the identity matrix $I_{10}$ decomposes into three rational idempotent orthogonal eigenprojectors of ranks **`1 + 5 + 4 = 10`** (eigenvalues $3, 1, -2$):

$$E_0 = \frac{1}{10} J_{10} \;(\mathrm{rank}\; 1), \qquad E_1 = \frac{1}{6}(2 A + 4 I_{10} - J_{10}) \;(\mathrm{rank}\; 5), \qquad E_2 = \frac{1}{15}(5 I_{10} - 5 A + J_{10}) \;(\mathrm{rank}\; 4),$$

satisfying $E_0 + E_1 + E_2 = I_{10}$, $E_i E_j = \delta_{ij} E_i$, and $A = 3 E_0 + E_1 - 2 E_2$. Alongside this spectral resolution, stacking nonunit modular source circulation with phase-jump step indicators across general $(m, b)$ yields constructive joint rank $\mathrm{rank} = m - m/\gcd(m, b) + 1$, and positive-definite covariance $C$ obeys the Mahalanobis Pythagorean split $e^T C^{-1} e = d_{\mathrm{visible}}^2 + d_{\mathrm{retained}}^2$.

## 6. Dedekind–Kummer `PrimeIdeal` Splitting, Kummer's 1847 Reagent $\beta$ & Essential Index Divisor $p = 2$

In a number field $K = \mathbb{Q}(\theta)$ of degree $n = \deg T$ with ring of integers $\mathbb{Z}_K$ and discriminant index $f_{\mathrm{ind}}^2 = \mathrm{disc}(T)/d_K$ ([`demonstrators/prime_constants_lenses_and_ideal_splitting.py`](../demonstrators/prime_constants_lenses_and_ideal_splitting.py)), decomposing rational primes $p\mathbb{Z}_K = \prod_{i=1}^g \mathfrak{p}_i^{e_i}$ ($\sum_{i=1}^g e_i f_i = n$) separates unobstructed monogenic reduction from essential index divisors (`evaluation order`: test $p \mid f_{\mathrm{ind}}$ FIRST):

1. **Unobstructed Dedekind–Kummer Splitting ($p \nmid f_{\mathrm{ind}}$) & Kummer's Reagent $\beta_i$**: Factoring $T(x) \equiv \prod_{i=1}^g \bar{\phi}_i(x)^{e_i} \pmod p$ gives $\mathfrak{p}_i = p\mathbb{Z}_K + \phi_i(\theta)\mathbb{Z}_K$ ($f_i = \deg \bar{\phi}_i$). Setting $\beta_i(\theta) \equiv \phi_i(\theta)^{e_i - 1}(T/\phi_i^{e_i})(\theta) \pmod p$ produces Kummer's valuation reagent $\beta_i \in \mathbb{Z}_K \setminus p\mathbb{Z}_K$ with $\beta_i \mathfrak{p}_i \subseteq p\mathbb{Z}_K$ and $v_{\mathfrak{p}_i}(\beta_i) = e_i - 1$, so iterating $\alpha \leftarrow (\beta_i \alpha)/p \in \mathbb{Z}_K$ computes exact $\mathfrak{p}_i$-adic valuations $v_{\mathfrak{p}_i}(\alpha)$ (e.g., $p = 7$ totally ramified $e = 6$ in $\mathbb{Q}(\zeta_7)$; $p \in \{5, 31\}$ totally split vs. $\{2,3,7,59,137\}$ inert in the $\mathrm{Disc} = 169$ real cubic subfield $x^3 + x^2 - 4x + 1 = 0$ of $\mathbb{Q}(\zeta_{13})$).
2. **Dedekind's 1878 Cubic $x^3 + x^2 - 2x + 8$ at Essential Index Divisor $p = 2$**: Here $\mathrm{disc}(T) = -2012 = 2^2(-503)$ and $d_K = -503$ with maximal-order basis $\Omega = (1, \theta, \eta = \frac{\theta^2 + \theta}{2})$ satisfying $\theta^2 = -\theta + 2\eta$, $\theta\eta = -4 + \theta$, $\eta^2 = -2 - 2\theta + \eta$. Modulo $2$, $\mathbb{Z}_K / 2\mathbb{Z}_K \cong \mathbb{F}_2^3$ splits via primitive orthogonal idempotents $(u_1, u_2, u_3) = (\theta,\, \theta + \eta,\, 1 + \eta)$ into **three** prime ideals $2\mathbb{Z}_K = \mathfrak{p}_1\mathfrak{p}_2\mathfrak{p}_3$ of norm $2$ ($e_i = f_i = 1$). Because $\mathbb{F}_2[x]$ has only **two** monic linear polynomials ($x$ and $x + 1$), $2 \mid [\mathbb{Z}_K : \mathbb{Z}[\alpha]]$ for **every** $\alpha \in \mathbb{Z}_K$: no single element can ever generate $\mathbb{Z}_K$ locally at $2$.
3. **Cyclotomic Valuation $v_p(\Phi_n(b))$, Sixth-Power Floor & Division-Free Section Primality**: Exact closed-form $v_p(\Phi_n(b))$ yields weighted wall incidence $\sum_{p \mid (b^N-1)} w(p) = \sum_{d \mid N}\sum_{p \mid \Phi_d(b)} w(p) - \sum_{p \mid \gcd(N, b^N-1)} v_p(N)w(p)$ and sharp floor $\omega(b^6 - 1) \ge 4$ ($b \ge 4$), while $v \ge 2$ is prime iff floor step $\gamma_m(v, 1) = \lfloor v/m \rfloor - \lfloor(v-1)/m\rfloor = 0$ for all $2 \le m < v$ (first firing at $m = \mathrm{lpf}(v)$).

## 7. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:linear_elimination`, $|K| = 25$)**: Evaluating Observation 1 at anchor `(-2, 2)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 5 - 1 = 4$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 20$ states ($M(x) = 24$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -15$ across $[-23, -15]$):

$$U(x; a) + E(x; a) = 4 + 20 = 24 = M(x), \qquad \frac{4}{24} + \frac{20}{24} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `(-2, 2)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 4, 0, 20)` (summing to `|K| = 25`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor); `U_min = 0 < U_max = 4` (mixed regular/singular rank-drop seam across `K`). Boundary sums (`z1 + z2 = +-4`) already isolate corners (`U = 0`), whereas balanced interior sums like `z1 + z2 = 0` pool up to 5 counter-flowing pairs (`U = 4`, `(-z, +z)`) until a second independent coordinate closes `|H(Omega)| = 1`. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `225` marginal output combinations, only `25` occur on valid states, leaving **`|N(R)| = 200` impossible joint pairs** (for instance `(0, (-2, -2)), (0, (-2, -1))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:linear_elimination` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 200$ inadmissible `(Obs 1, Obs 2)` pairs (`225 - 25 = 200`). Minimal cross-boundary interaction requires `3` bit(s) from Observation 2 ($\lceil \log_2(5) \rceil = 3$ across $U \in [0, 4]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:linear_elimination` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:linear_elimination`, Observation 1 fiber size reaches `|H(p)| <= 5` (with `U(x; a) = 4` here and `U <= 4` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:linear_elimination`).
- **Verified Equation Domains**:
  - **`interaction_constitution:linear_elimination`** (`|K| = 25`, attained output pairs `|A(R)| = 25`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 9 x 25 = 225`, **impossible joint pairs `|N(R)| = 200`**): `|H(p)| in [1, 5]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 4]`, span `M in [24, 24]`, contrast `D in [-23, -15]`. Anchor `(-2, 2)` -> `Obs 1 = 0`, `Obs 2 = (-2, 2)` (`|H(p)|=5`, `E=20`, `|H(Omega)|=1`, `U=4`, `M=24`, `D=-15`).
  - **`interaction_constitution:passive_storage_balance`** (`|K| = 25`, attained output pairs `|A(R)| = 25`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 6 x 25 = 150`, **impossible joint pairs `|N(R)| = 125`**): `|H(p)| in [1, 8]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 7]`, span `M in [24, 24]`, contrast `D in [-23, -9]`. Anchor `(-2, -1)` -> `Obs 1 = 5/2`, `Obs 2 = ((-1, 3), -1, -1)` (`|H(p)|=8`, `E=17`, `|H(Omega)|=1`, `U=7`, `M=24`, `D=-9`).
  - **`magnetic:cycle_flux_return`** (`|K| = 27`, attained output pairs `|A(R)| = 27`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 7 x 27 = 189`, **impossible joint pairs `|N(R)| = 162`**): `|H(p)| in [1, 7]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 6]`, span `M in [26, 26]`, contrast `D in [-25, -13]`. Anchor `('cycle', -1, 0, 1)` -> `Obs 1 = 0`, `Obs 2 = (-1, 0, 1)` (`|H(p)|=7`, `E=20`, `|H(Omega)|=1`, `U=6`, `M=26`, `D=-13`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`CONCEPT-LINEAR-ARITHMETIC`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 20` excluded (distinct from 7-bit complement `0x7F ^ 0x67 = 0x18` = `0x18 (CAN)`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 4` unresolved (`U in [0, 4]`, `U + E = 24 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 200$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 25 \hookrightarrow K'$; 12-bit vector `0x579` (`128/4096` closures, key `A0_SINGLETON_JOINT`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`, `A10_MULTI_SCENE_ROLE`; attribute `A1_PRINTABLE_MIRROR` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 8. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`CONCEPTS/00_SCENE_AND_INDEX_ATLAS.md`](00_SCENE_AND_INDEX_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: linear maps, rank, nullity, matrix multiplication, transpose, inverse, determinant, trace, idempotent projectors, eigenvalues, graph Laplacian, gcd, lcm, multiplicative order, discrete log, $v_p$, Euler totient, Möbius, divisor count/sum, radical, binomial, Hamming weight
- **Typed Greek Operations**: `Phi` & `phi` ($\varphi(n)$, $|K(\mathrm{op})|=34$ and $72$), `tau` ($\tau(n)$, $|K(\mathrm{op})|=24$), `omega` (`greek_operation_rows('omega')`, $|K(\mathrm{op})|=24$, returning $(\omega(n), \mathrm{prime\_support}(n))$ from which $\Omega(n) = \sum e_i$ is read directly), `rho` ($\gcd(b,m)$ unit vs. non-unit branches)
- **Latin & Companion Roles**: [`LAT-G`](../FIELDS/04_NUMERALS_AND_CODES/LAT_G_DOSSIER.md) (`gcd`), [`LAT-L`](../FIELDS/08_PHYSICS/LAT_L_DOSSIER.md) (`lcm`, `Laplacian`), [`LAT-O`](../FIELDS/01_RELATIONS/LAT_O_DOSSIER.md) (`ord`), [`LAT-R`](../FIELDS/01_RELATIONS/LAT_R_DOSSIER.md) (`rank`, `rad`), [`LAT-D`](../FIELDS/05_NOTATION/LAT_D_DOSSIER.md) (`det`), [`LAT-T`](../FIELDS/06_DESCRIPTION/LAT_T_DOSSIER.md) (`trace`, `transpose`), [`LAT-P`](../FIELDS/03_ARITHMETIC/LAT_P_DOSSIER.md) & [`LAT-Q`](../FIELDS/03_ARITHMETIC/LAT_Q_DOSSIER.md) (`proj` $P + Q = I$)
- **Verified Equation Domains**: `interaction_constitution:linear_elimination`, `interaction_constitution:passive_storage_balance`, `magnetic:cycle_flux_return`
- **Primary Integer & Combinatorial Invariants**: Greatest common divisor $\gcd(n, k)$, prefix least common multiple $\mathrm{lcm}(1, \dots, n)$, Euler totient $\varphi(n)$, squarefree radical $\mathrm{rad}(n) = \prod_{p \mid n} p$, distinct and total prime-factor counts $(\omega(n), \Omega(n))$
- **Complementary & Kernel Invariants**: Euler cototient $n - \varphi(n)$ counting non-units $\gcd(k, n) > 1$, prime-exponent multiplicity excess $\Omega(n) - \omega(n)$, powerful cofactor $n / \mathrm{rad}(n)$ annihilated by $\mathrm{rad}$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `(-2, 2)` in `interaction_constitution:linear_elimination` ($|K| = 25$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 5$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:linear_elimination`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`CONCEPT-LINEAR-ARITHMETIC`)**: What observable $O(\text{role}; x)$ and variation law does `CONCEPT-LINEAR-ARITHMETIC` evaluate on `interaction_constitution:linear_elimination`, and how does its 7-bit mirror `0x7F ^ 0x67` differ from carrier exclusion?
4. **$K_6$ Cut–Cycle Hodge Decomposition (`5 + 10 = 15`) & Block Schur Kernel Isomorphism**: Why does endpoint potential reconstruction $\hat{p} = \frac{1}{6} D^* f$ on $K_6$ preserve cycle circulation $c$, and when does $u_I \mapsto (u_I, -B_{JJ}^{-1} B_{JI} u_I)$ give $\ker(B / B_{JJ}) \cong \ker(B)$?
5. **Petersen `SRG(10, 3, 0, 1)` Orthogonal Eigenprojectors (`1 + 5 + 4 = 10`)**: Verify that $E_0 = \frac{1}{10}J_{10}$, $E_1 = \frac{1}{6}(2A + 4I_{10} - J_{10})$, and $E_2 = \frac{1}{15}(5I_{10} - 5A + J_{10})$ sum to $I_{10}$ and state their ranks.
6. **Dedekind's 1878 Essential Index Divisor (`p = 2` in $x^3 + x^2 - 2x + 8$)**: Why does $2$ divide $[\mathbb{Z}_K : \mathbb{Z}[\alpha]]$ for every $\alpha \in \mathbb{Z}_K$, and how do Frobenius idempotents split $2\mathbb{Z}_K$?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 5 - 1 = 4$ and $E(x; a) = |K| - |H(p)| = 25 - 5 = 20$, with $4 + 20 = 24 = M(x)$ (`4/24 + 20/24 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 225$ marginal grid combinations, $|A(R)| = 25$ occur, leaving **$|N(R)| = 200$** impossible joint output pairs.
- **Answer 3**: `CONCEPT-LINEAR-ARITHMETIC` evaluates `O(LIN_ARITH; M, v) = (im_Z(M), Sat(im_Z(M)) / im_Z(M), Schur det(C)*det(A - B*C^(-1)*B^T))` with variation law `Fano star matrix det(L_fano) = 24 = 2^3 * 3 carries nontrivial integral Bockstein torsion at both p=2 and p=3`. Its 7-bit ASCII mirror is `0x7F ^ 0x67 = 0x18` (`24` = `0x18 (CAN)`, `103 + 24 = 127`, bit weight `5 + 2 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 20`) depends strictly on the declared domain $K$.
- **Answer 4**: On $K_6$, $D^* D = 6 I_6 - J_6$ gives orthogonal projectors $P_{\mathrm{cut}} = \frac{1}{6} D D^*$ (`rank 5`) and $P_{\mathrm{cyc}} = I_{15} - \frac{1}{6} D D^*$ (`rank 10`); for $f = D p + c$ ($D^* c = 0$), $D\hat{p} = \frac{1}{6} D D^* f = P_{\mathrm{cut}} f = D p$, so the residual $f - D\hat{p} = P_{\mathrm{cyc}} f = c$ retains the full 10-dimensional cycle circulation untouched. For block operator $B$, $u_I \mapsto (u_I, -B_{JJ}^{-1} B_{JI} u_I)$ is an exact kernel isomorphism whenever $B_{JJ}$ is invertible, whereas singular $B_{JJ}$ requires the generalized Schur relation ($B_{JI} u_I \in \mathrm{im}\,B_{JJ}$ plus $\ker B_{JJ} \cap \ker B_{IJ}$).
- **Answer 5**: Summing coefficients gives $(0 + \frac{4}{6} + \frac{5}{15})I_{10} + (0 + \frac{2}{6} - \frac{5}{15})A + (\frac{1}{10} - \frac{1}{6} + \frac{1}{15})J_{10} = I_{10} + 0\cdot A + 0\cdot J_{10} = I_{10}$, with traces $\mathrm{tr}(E_0) = 1$, $\mathrm{tr}(E_1) = (0 + 40 - 10)/6 = 5$, and $\mathrm{tr}(E_2) = (50 - 0 + 10)/15 = 4$ (`1 + 5 + 4 = 10`).
- **Answer 6**: On $\Omega = (1, \theta, \eta = (\theta^2+\theta)/2)$, modulo $2$ the primitive orthogonal idempotents $(u_1, u_2, u_3) = (\theta, \theta+\eta, 1+\eta)$ establish $\mathbb{Z}_K / 2\mathbb{Z}_K \cong \mathbb{F}_2 \times \mathbb{F}_2 \times \mathbb{F}_2$, splitting $2\mathbb{Z}_K = \mathfrak{p}_1\mathfrak{p}_2\mathfrak{p}_3$ into `3` distinct prime ideals of residue degree $f_i = 1$. Any monogenic order $\mathbb{Z}[\alpha]$ with odd index would force $\mathbb{F}_2[x]/(\bar{g}(x)) \cong \mathbb{F}_2^3$, impossible because $\lvert\mathbb{F}_2\rvert = 2 < 3$ provides only two monic linear factors $x$ and $x + 1$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Fourier & Walsh](FOURIER_WALSH_TRIG_DOSSIER.md) · **[Concepts & Continuum](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [ISO MathML](MATHML_PRESENTATION_AND_CONTENT_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
