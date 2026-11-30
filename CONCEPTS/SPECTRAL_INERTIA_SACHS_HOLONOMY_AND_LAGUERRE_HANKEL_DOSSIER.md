# Spectral Inertia, Complex Sachs–Harary Holonomy, Laguerre–Hankel Blindness, and Cup-Product Separation

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Concepts & Continuum](README.md)** · ← [Certified Intervals & Arrow](CERTIFIED_INTERVALS_CAUSAL_DO_AND_ARROW_KKT_DOSSIER.md) \| [General Continuation](GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Standalone Standard:** Every definition, matrix, polynomial countermodel, proof, and failing twin in this dossier is self-contained inline, with zero reliance on external theorem labels or sibling files.

---

## 1. Misunderstanding Addressed, Intuition & Scope

- **Misunderstanding Addressed:** Treating nonzero 2-cocycle obstructions ($H^2 \neq 0$) as automatic spectral failure ($n_-(H) > 0$), trusting low-order Laguerre or $2 \times 2$ Hankel positivity checks as proofs of real-rootedness, freezing non-tree graph edges to real weights, or treating rational Betti numbers $\beta_k$ as complete topological invariants.
- **Space Bridged:** Between algebraic extensions and positive-semidefinite Gram forms; between finite-order moment positivity and asymptotic spectral inertia; and between cohomology/cup-product torsion and rational Betti ranks.
- **Concrete Picture (`F(x) = (x^2 - 1)(x^4 + 4)`):** Compute the first Laguerre expression $L_1(F)(x) = F'(x)^2 - F(x)F''(x)$: it stays strictly positive for every $x \in \mathbb{R}$, even though $F$ has four non-real roots. A check that stops at $L_1 \ge 0$ falsely passes $F$, whereas the $2 \times 2$ Hankel determinant $\det H_2$ catches the non-real roots immediately.

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
| :--- | :--- | :--- | :--- |
| `C_3, r = 1/2, theta = pi` | `det G = 0` (`PSD`) | `theta = pi` (worst-case holonomy) | **Reference State** ($r_* = 1/2$ tight ceiling) |
| `C_3, r = 4/7, theta = pi/2` | `det G = 1 - 3(16/49) > 0` | `theta = pi` gives `-121/343 < 0` | **Unresolved Alias** (real-edge check misses phase break) |
| `C_3, r = 4/7, theta = pi` | `det G = -121/343 < 0` | `n_-(G) = 1 > 0` | **Excluded State** (indefinite) |

---

## 2. Persistence-Under-Repair Trichotomy & Complex $\mathbb{Q}[i]$ Sachs–Harary Holonomy

1. **Three Distinct Obstruction Types Under Re-Sectioning:**
   - **`REPAIRABLE`:** An exact 2-coboundary $\delta h$ removed by shifting the section $s \mapsto s + h$.
   - **`DISPLACEABLE` yet spectrally positive:** A nonzero cohomology class $[\omega] \neq 0 \in H^2(Q, A_\phi)$ that still admits a positive-definite inner product. On $(\mathbb{Z}/2\mathbb{Z})^2$, the Pauli matrices $X, Z$ satisfy $XZ = -ZX$ (non-trivial 2-cocycle, no homomorphic lift), yet their normalized Hilbert–Schmidt Gram matrix $\frac{1}{2}\operatorname{tr}(U_a^\dagger U_b) = I_4 \succ 0$ is strictly positive definite.
   - **`INCOMPATIBLE`:** Strictly positive negative Sylvester index $n_-(H) > 0$, invariant under every invertible congruence $P^T H P$ and permanently blocking positivity.
   *Failing Twin:* Inferring $n_-(G) > 0$ from $XZ = -ZX$ confuses a `DISPLACEABLE` extension cocycle with an `INCOMPATIBLE` Sylvester signature.

2. **Complex $\mathbb{Q}[i]$ Sachs–Harary Holonomy & Exact $r_* = 1/2$ Ceiling:**
   For any Hermitian graph Gram matrix $G_\Gamma$ with $1$ on the diagonal and arbitrary complex edge weights $g_{uv} = \overline{g_{vu}} \in \mathbb{Q}[i]$, local vertex rephasings $G \mapsto D G D^\dagger$ ($|d_u| = 1$) leave $\det G_\Gamma$ invariant identically because every term in the permutation expansion decomposes into disjoint 2-cycles ($|g_e|^2$) and oriented cycles $\vec{C}$ of length $\ell \ge 3$ paired with their conjugates ($2\operatorname{Re}\prod_{e \in C} g_e$):
   $$\det G_\Gamma = \sum_{\mathcal{C}} (-1)^{|\mathcal{C}_{K_2}|} \prod_{e \in \mathcal{C}_{K_2}} |g_e|^2 \prod_{\vec{C} \in \mathcal{C}_{\ge 3}} (-1)^{\ell(C)-1}\,2\operatorname{Re}\!\left(\prod_{e \in C} g_e\right).$$
   On an $n$-cycle $C_n$ with uniform edge magnitude $|g_e| = r$ and total loop holonomy $\theta = \sum \phi_e$, this specializes to $\det G_{C_n}(r, \theta) = 2 r^n [T_n(1/(2r)) - (-1)^n \cos\theta]$ ($T_n$ Chebyshev of the first kind). On $C_3$ ($T_3(x) = 4x^3 - 3x$), $\det G_{C_3}(r, \theta) = 1 - 3r^2 + 2r^3\cos\theta$. At worst-case phase $\theta = \pi$, $1 - 3r^2 - 2r^3 = (1 + r)^2(1 - 2r) \ge 0 \iff r \le 1/2$, locking the all-phases-admissible ceiling at **$r_* = 1/2$** ($\det G_{C_3}(1/2, \pi) = 0$).
   *Failing Twin:* Guessing $r_* = 1/\sqrt{3} \approx 0.577$ fails immediately at $r = 4/7 \approx 0.571 < 1/\sqrt{3}$ with $\theta = \pi$: $\det G_{C_3}(4/7, \pi) = 1 - 3(16/49) - 2(64/343) = -121/343 < 0$.

---

## 3. Discrete Spectral Inertia, Singular-Boundary Cross-Coupling & Laguerre–Hankel Blindness

1. **Asymptotic Spectral Inertia & Cross-Coupling Trap:**
   For any conjugation-invariant atomic measure with countable compact support accumulating solely at $0$ and $\sum |w_j| < \infty$, the asymptotic negative Sylvester index of the Hankel moment matrices $H_N = (m_{i+j})_{0 \le i,j < N}$ satisfies:
   $$\sup_N n_-(H_N) = \#\{\text{negative-weight real atoms}\} + \#\{\text{non-real conjugate pairs}\}.$$
   Even when diagonal sub-blocks look semidefinite, cross-coupling touching $\ker H_k$ forces indefiniteness: for $\nu = -2\delta_1 + \delta_2 + \delta_3$ (total mass $m_0 = -2 + 1 + 1 = 0$, $m_1 = -2 + 2 + 3 = 3$, $m_2 = -2 + 4 + 9 = 11$), $H_1 = [0] \succeq 0$ and the shifted block $H_1^{(z^2)} = [11] \succ 0$ are both nonnegative, yet $\det H_2 = 0 \cdot 11 - 3^2 = -9 < 0$.

2. **Exact Laguerre–Hankel Newton Bridge & Infinite Blindness Ladder:**
   Define $L_m(P)(x) = (-1)^m [t^{2m}]\,P(x + t)P(x - t)$ and reciprocal squares $y_k(x) = (x - r_k)^{-2}$ over the roots $r_1, \dots, r_d$ of $P$. Then $L_m(P)(x)/P(x)^2 = e_m(y_1(x), \dots, y_d(x))$ is the $m$-th elementary symmetric polynomial in $y_k(x)$, linked to pinned Hankel power sums $s_j(x) = \sum_k y_k(x)^j$ by Newton's identities $m\,e_m = \sum_{j=1}^m (-1)^{j-1} e_{m-j} s_j$.
   - On $F(x) = (x^2 - 1)(x^4 + 4)$, $L_1(F) > 0$ globally on $\mathbb{R}$, $L_2(F)(1) = -151 < 0$, and $L_3 \dots L_6 > 0$ return positive.
   - On $P_k(x) = x^k(x^2 + 1)$, $L_m(P_k)(x)$ stays nonnegative through level $m = k$ for $1 \le k \le 6$, hits exact double-root tangency $(6x^2 - 1)^2$ at $k = 7$, opens a negative interval $(9x^2 - 1)(5x^2 - 1)$ at $k = 8$, and pushes the first Laguerre failure level to $m^*(k) \sim k - \sqrt{k}/2 \to \infty$, whereas the $2 \times 2$ Hermite/Hankel determinant catches **every** $P_k$ at fixed order $N = 2$ ($\det H_2 = -2(k + 2) < 0$).

---

## 4. Alexander–Whitney Cup Products & Integral Torsion Beyond Betti Numbers

Rational Betti numbers $\beta = (\beta_0, \beta_1, \beta_2)$ erase both integral torsion and multiplicative cohomology structure:
1. **Integral Torsion ($\mathbb{R}P^2$):** The 6-vertex triangulation of the real projective plane $\mathbb{R}P^2$ has rational Betti vector $\beta = (1, 0, 0)$ (identical to a contractible point over $\mathbb{Q}$), yet integer Smith Normal Form of $\partial_2$ exposes $H_1(\mathbb{R}P^2; \mathbb{Z}) = \mathbb{Z}/2\mathbb{Z}$.
2. **Alexander–Whitney Cup Product ($T^2$ vs. $S^2 \vee S^1 \vee S^1$):** The 7-vertex triangulation of the 2-torus $T^2$ and the wedge sum $S^2 \vee S^1 \vee S^1$ share the **exact same** Betti numbers $\beta = (1, 2, 1)$ and zero torsion. Evaluating the simplicial Alexander–Whitney cup pairing $\langle \alpha \smile \beta, [M]\rangle = \sum_{(v_0,v_1,v_2)} \alpha(v_0, v_1)\,\beta(v_1, v_2)$ on a $H^1$ basis gives a $2 \times 2$ Gram matrix with $\det = 49 \neq 0$ on $T^2$ (nondegenerate intersection form) versus $\det = 0$ on $S^2 \vee S^1 \vee S^1$.

*Failing Twin:* Declaring two triangulated spaces homotopy-equivalent from matching $\beta = (1, 2, 1)$ conflates $T^2$ with $S^2 \vee S^1 \vee S^1$.

---

## 5. Null-Place & Boundary Conditions

| Condition | Exact Behavior |
| :--- | :--- |
| **Repairable vs. Displaceable** | A nonzero 2-cocycle (`XZ = -ZX`) can still yield `G_HS = I_4 > 0`, whereas `n_-(H) > 0` is congruence-invariant. |
| **Worst-Case Loop Holonomy** | On $C_3$, all-phases positivity locks at $r_* = 1/2$, not $1/\sqrt{3}$. |
| **Rational Betti Blindness** | $\beta = (1, 2, 1)$ cannot distinguish $T^2$ ($\det = 49$) from $S^2 \vee S^1 \vee S^1$ ($\det = 0$). |

---

## 6. Quick Verification Questions

1. Why does $r = 4/7 < 1/\sqrt{3}$ fail on a complex 3-cycle $C_3$?
2. Why does $L_1(F) > 0$ fail to certify real-rootedness for $F(x) = (x^2 - 1)(x^4 + 4)$?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

1. At $\theta = \pi$, $\det G_{C_3}(r, \pi) = (1+r)^2(1-2r)$, which turns negative for all $r > 1/2$; at $r = 4/7$, $\det G_{C_3}(4/7, \pi) = -121/343 < 0$.
2. $L_1(F)(x)/F(x)^2 = \sum (x - r_k)^{-2}$ can remain positive everywhere on $\mathbb{R}$ when real roots dominate complex pairs, whereas $\det H_2$ detects the negative Sylvester inertia directly.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Certified Intervals & Arrow](CERTIFIED_INTERVALS_CAUSAL_DO_AND_ARROW_KKT_DOSSIER.md) · **[Concepts & Continuum](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [General Continuation](GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
