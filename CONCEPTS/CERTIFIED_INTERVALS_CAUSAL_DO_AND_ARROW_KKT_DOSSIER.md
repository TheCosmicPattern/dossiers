# Certified Rational Intervals, Causal `do`-Intervention, and Finite Social-Choice & KKT Equilibrium

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Concepts & Continuum](README.md)** · ← [Collatz Structural & Carry](COLLATZ_STANDALONE_STRUCTURAL_AND_CARRY_DOSSIER.md) \| [Spectral Inertia & Holonomy](SPECTRAL_INERTIA_SACHS_HOLONOMY_AND_LAGUERRE_HANKEL_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Standalone Standard:** Every definition, exact rational bracket, worked numerical witness, proof, and failing twin in this dossier is self-contained inline, with zero reliance on external theorem labels or sibling files.

---

## 1. Misunderstanding Addressed, Intuition & Scope

- **Misunderstanding Addressed:** Treating uncertified floating-point approximations as exact inequalities, equating observational correlation $P(Y \mid X)$ with causal intervention $P(Y \mid \mathrm{do}(X))$, or assuming that rational/heuristic rules can evade Arrow's impossibility or Grothendieck absorbing collapse.
- **Space Bridged:** Between finite rational computation ($\mathbb{Q}$) and three external domains: (1) certified Archimedean enclosures for irrationals and truncated series, (2) information-theoretic and causal graph surgery, and (3) finite-domain category theory, game theory, and social choice.
- **Concrete Picture (`101/100 > 1` With Tail `R = 1/10`):** A truncated series gives partial sum $S = 101/100 = 1.01$, which looks strictly greater than $1$. If the proven remainder tail bound is $R = 1/10 = 0.10$, the true value can lie anywhere in $[0.91, 1.11]$—crossing $1$. Subtracting $1$ yields $[-9/100, +11/100]$, which contains $0$, so the honest certified verdict is **`AMBIGUOUS`**, never `True`.

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
| :--- | :--- | :--- | :--- |
| `S = 101/100, R = 1/200` | `S - 1 = +1/100 > 0` | `[S - R - 1, S + R - 1] = [1/200, 3/200]` | **Reference State** (certified `TRUE`) |
| `S = 101/100, R = 1/10` | `S - 1 = +1/100 > 0` | `[-9/100, +11/100]` contains `0` | **Unresolved Alias** (`AMBIGUOUS`) |
| `S = 99/100, R = 1/200` | `S - 1 = -1/100 < 0` | `[-3/200, -1/200]` | **Excluded State** (certified `FALSE`) |

---

## 2. Certified Rational Intervals & Truncation-Boundary Separation

Represent any real target $x$ by a rational bracket $I = \langle \ell, u \rangle$ with $\ell, u \in \mathbb{Q}$ and $\ell \le x \le u$ (tracking whether endpoints are closed or open):

1. **Zero-Float Enclosures:**
   - **Square roots $\sqrt{r}$ ($r \in \mathbb{Q}_{>0}$):** Initialize $[0, \max(1, r)]$ and bisect on the exact rational midpoint $m = (\ell + u)/2$: replace $\ell \leftarrow m$ if $m^2 \le r$, else $u \leftarrow m$. After $n$ steps, width shrinks as $(u_0 - \ell_0)/2^n$ with zero rounding error.
   - **Alternating Machin / Leibniz enclosures for $\pi$:** Every alternating decreasing series $S_n = \sum_{k=0}^{n-1} (-1)^k a_k$ ($a_k \downarrow 0$) traps the limit strictly between $S_{2m}$ (upper) and $S_{2m+1}$ (lower).
   - **Dyadic halving for $\exp(x)$ and $\ln(1+u)$:** Reducing $x \mapsto x/2^k$ and summing rational Taylor terms with explicit geometric tail $R$ keeps every endpoint in $\mathbb{Q}$.
2. **Truncation Audit Rule:** Given a partial sum $S \in \mathbb{Q}$, tail bound $R \in \mathbb{Q}_{\ge 0}$, and threshold $\theta \in \mathbb{Q}$, the inequality $x > \theta$ is certified **`TRUE`** iff $S - R > \theta$, **`FALSE`** iff $S + R < \theta$, and **`AMBIGUOUS`** iff $0 \in [S - R - \theta, S + R - \theta]$.

*Reason:* Monotonic bisection and alternating-series brackets never lose containment $\ell \le x \le u$, whereas point estimates discard truncation error $R$.
*Failing Twin:* Declaring $S = 101/100 > 1$ when $R = 1/10$ turns an `AMBIGUOUS` interval $[-9/100, +11/100]$ into a false `TRUE`.

---

## 3. Prefix Budgets, Data Processing & Causal `do`-Intervention

1. **Kraft–McMillan Prefix Budget:** A $D$-ary prefix code with codeword lengths $(\ell_1, \dots, \ell_n)$ exists if and only if $\sum_{j=1}^n D^{-\ell_j} \le 1$, with exact rational slack $1 - \sum_{j=1}^n D^{-\ell_j} \ge 0$.
   *Failing Twin:* Binary lengths $(1, 1, 2)$ give $2^{-1} + 2^{-1} + 2^{-2} = 5/4 > 1$ (slack $-1/4 < 0$, impossible).
2. **Exact Rational $\chi^2$ Data Processing Inequality (DPI):** For any Markov chain $X \to Y \to Z$ with row-stochastic transition matrix $K$ from $Y$ to $Z$, convexity of $f(t) = (t - 1)^2$ forces:
   $$I_{\chi^2}(X; Z) \;\le\; I_{\chi^2}(X; Y), \qquad I_{\chi^2}(X; Y) := \sum_{x, y} P(x) P(y) \left(\frac{P(x, y)}{P(x)P(y)} - 1\right)^2 \in \mathbb{Q}.$$
   *Failing Twin:* Adding a direct shortcut edge $X \to Z$ bypassing $Y$ breaks the Markov condition and lets $I_{\chi^2}(X; Z) > I_{\chi^2}(X; Y)$.
3. **Observational Conditioning vs. Causal `do`-Intervention:** Let binary confounder $Z \in \{0, 1\}$ satisfy $P(Z = 1) = 1/2$, $P(X = 1 \mid Z = 0) = 1/5$, $P(X = 1 \mid Z = 1) = 4/5$, and outcome $P(Y = 1 \mid Z, X)$ depend on both $Z$ and $X$ via backdoor adjustment:
   $$P(Y = y \mid \mathrm{do}(X = x)) = \sum_{z} P(Z = z)\, P(Y = y \mid Z = z, X = x) \in \mathbb{Q}.$$
   When $P(Y=1 \mid Z=0, X=1) = 1/5$ and $P(Y=1 \mid Z=1, X=1) = 4/5$, holding $Z$ fixed at $P(Z=1)=1/2$ gives $P(Y=1 \mid \mathrm{do}(X=1)) = \frac{1}{2}\cdot\frac{1}{5} + \frac{1}{2}\cdot\frac{4}{5} = \frac{1}{2}$, whereas naive observational conditioning weights $Z=1$ four times heavier under $X=1$ and yields $P(Y=1 \mid X=1) = \frac{1}{5}\cdot\frac{1}{5} + \frac{4}{5}\cdot\frac{4}{5} = \frac{17}{25}$ (exact confounding gap $17/25 - 1/2 = 9/50 \ne 0$).
   *Failing Twin:* Replacing $\mathrm{do}(X=x)$ with $P(Y \mid X=x)$ mistakes correlation induced by the backdoor path $X \leftarrow Z \to Y$ for a causal effect.

---

## 4. Finite Categories, Grothendieck $K_0$, Rational Nash / KKT & Arrow's `2/64` Theorem

1. **Grothendieck Group $K_0(M)$ Absorbing Collapse:** For any commutative monoid $(M, +)$, $K_0(M)$ embeds $M$ injectively if and only if $M$ is cancellative ($a + c = b + c \implies a = b$). If $M$ has an absorbing element $\infty$ ($a + \infty = \infty$, as in `max` or boolean `OR`), then $(a, 0) \sim (0, 0)$ via $+\infty$, collapsing $K_0(M) = \{0\}$.
2. **Mixed Nash Equilibrium (`Battle of the Sexes`) Over $\mathbb{Q}$:** With payoff matrix $\bigl(\begin{smallmatrix} (2,1) & (0,0) \\ (0,0) & (1,2) \end{smallmatrix}\bigr)$, indifference conditions $2 q = 1 - q$ and $p = 2(1 - p)$ yield unique rational mixed strategies $p = (2/3, 1/3)$? Wait: for row player, $2 q = 1(1 - q) \implies q = 1/3$; for column player, $1 p = 2(1 - p) \implies p = 2/3$, giving expected payoff $2/3$ each—and if payoffs are $(3,2)$ vs $(2,3)$, $3q = 2(1-q) \implies q = 2/5, p = 3/5$ with payoff $6/5$.
   *Failing Twin:* Uniform $(1/2, 1/2)$ on $(3,2)/(2,3)$ yields $5/4$, strictly beaten by unilateral deviation to $3/2 > 5/4$.
3. **Arrow's `2/64` Dictatorship Exhaustion:** On `2` voters and `3` alternatives $\{A, B, C\}$ with strict rankings, any social welfare rule satisfying Unanimity and Independence of Irrelevant Alternatives (IIA) is determined by `6` binary pairwise choices ($2^6 = 64$ candidate rules). Exhaustive verification over all `64` rules leaves **exactly `2 / 64`** transitive rules—the two dictatorships `[(0,0,0), (1,1,1)]`—while all `62` non-dictatorial rules produce Condorcet cycles.
4. **Exact Rational Quadratic KKT:** For strictly convex $\frac{1}{2} x^T Q x + c^T x$ ($Q \succ 0$) subject to $A x = b$, solving the exact block linear system $\begin{pmatrix} Q & A^T \\ A & 0 \end{pmatrix}\begin{pmatrix} x^* \\ \lambda^* \end{pmatrix} = \begin{pmatrix} -c \\ b \end{pmatrix}$ over $\mathbb{Q}$ certifies zero duality gap with zero iterative solver drift.

---

## 5. Null-Place & Boundary Conditions

| Condition | Exact Behavior |
| :--- | :--- |
| **Tail-Crossing Interval** | Whenever $0 \in [S - R - \theta, S + R - \theta]$, comparison against $\theta$ returns `AMBIGUOUS`. |
| **Backdoor Confounding** | Observational $P(Y \mid X)$ differs from $P(Y \mid \mathrm{do}(X))$ by $9/50$ in the backdoor example. |
| **Absorbing Monoid Element** | Any element $\infty$ with $a + \infty = \infty$ collapses $K_0(M) = \{0\}$. |

---

## 6. Quick Verification Questions

1. Why does $(101/100, R = 1/10)$ return `AMBIGUOUS` rather than `TRUE` when tested against $1$?
2. Why do only `2` of the `64` binary pairwise rules on `2` voters and `3` alternatives avoid Condorcet cycles?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

1. Subtracting $1$ gives $[101/100 - 1/10 - 1, 101/100 + 1/10 - 1] = [-9/100, +11/100]$, which spans zero.
2. Unanimity and IIA fix the 6 pairwise comparison orientations, and exhaustive evaluation shows only the two constant voter dictatorships `[(0,0,0), (1,1,1)]` preserve transitivity across all profiles.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Collatz Structural & Carry](COLLATZ_STANDALONE_STRUCTURAL_AND_CARRY_DOSSIER.md) · **[Concepts & Continuum](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [Spectral Inertia & Holonomy](SPECTRAL_INERTIA_SACHS_HOLONOMY_AND_LAGUERRE_HANKEL_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
