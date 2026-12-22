# `FOUNDATIONAL-RESIDUAL` (`RESIDUAL`) — Section Fiber x - s(q(x)), Addition Cocycle & Coboundary Cancellation

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **Foundational Core** · ← [R (Relation)](../R/R_DOSSIER.md) \| [UNDERSCORE (_)](../UNDERSCORE/UNDERSCORE_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: The Foundational Residual Dossier — Section Fiber $x - s(q(x))$, Addition Cocycle $\kappa_s$, Pinned Code Residual $\nabla_r f$ & Coboundary Cancellation

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`FOUNDATIONAL-RESIDUAL`)**: Formalizes `r(x; s) = x - s(q(x))` across binary addition carries, section coboundaries `kappa`, pinned `[7,4,3]` differences `nabla_r f`, and `280/d` unblinders (`'r' ^ CR = 0x7F`, `114 ^ 13 = 127`, `alphabet_encoding_return`).
- **7-Bit Complement & Parity Geometry**: `0x35` ('5') $\oplus \mathtt{0x7F} = \mathtt{0x4A}$ ('J'; `53 + 74 = 127`, bit-weights `4 + 3 = 7`) — distinct from carrier exclusion ($E = 115$).
- **Concrete Picture (`FOUNDATIONAL-RESIDUAL` on `alphabet encoding return`)**: At the family of `R` and `r` the codepoints are 82 and 114. Either may represent the family. Displacement zero is possible at either letter, yet their separation of 32 survives every shared choice. A singleton also has displacement zero. The surrounding alternatives distinguish these zeros. The 117 inscriptions need no group operation.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Logic · Arithmetic · Description) |
|---|---|---|
| **`FOUNDATIONAL-RESIDUAL`** | Folds case or compatibility glyphs together without recording the omitted case bit or codepoint branch. | Adjoins discrete codepoint and case-posture metadata to glyph family (`U -> 0`); retains quantization remainders (`r = bx mod m`) alongside quotient steps (`q = floor(bx/m)`) to reconstruct exact full-precision inner products. |

- **Minimal Executable Witness (`interaction_constitution:alphabet_encoding_return`, $|K| = 117$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `('U+03B5', 949)` retains $|H(p)| = 2$ compatible candidates (`1` reference state + **$U = 1$ unresolved aliases**) and leaves **$E = 115$ excluded states** ($U + E = 1 + 115 = 116 = M(x)$), with **$|N(R)| = 7722$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 1$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "FOUNDATIONAL-RESIDUAL"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('U+03B5', 949)` | `('case-family', 'Greek', 'epsilon')` | `('GR-epsilon', 'Greek:lower:epsilon', cp=949)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('U+0395', 917)` | `('case-family', 'Greek', 'epsilon')` | `('GR-epsilon', 'Greek:upper:epsilon', cp=917)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('A', 65)` | `('case-family', 'Latin', 'A')` | `('LAT-A', 'Latin:upper:A', cp=65)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('B', 66)` | `('case-family', 'Latin', 'B')` | `('LAT-B', 'Latin:upper:B', cp=66)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`FOUNDATIONAL-RESIDUAL`) |
|---|---|
| **Identifier & Notation** | `FOUNDATIONAL-RESIDUAL` (`RESIDUAL`) — **Section Fiber $x - s(q(x))$, Addition Cocycle $\kappa_s$, Pinned Code Residual $\nabla_r f$** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x35` (`53`, `0b0110101`, 4-bit codeword `0100`) $\leftrightarrow$ `0x4A` (`74` = `'J'`; `53 + 74 = 127`, bit weight `4 + 3 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:alphabet_encoding_return` ($\lvert K \rvert = 117$, $\lvert H(p) \rvert \in [1, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('U+03B5', 949)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `('r', 114) in alphabet_encoding_return (\|K\| = 117), with case family q and a representative s per family` \| **Evaluation**: `Codepoint displacement x - s(q(x)). With the same section the codepoint is s(q(x)) + displacement` \| **Difference**: `'r' (0x72) ^ CR (0x0D) == 0x7F. Relative to R, r has displacement 32. Relative to r, R has displacement -32. Singletons have displacement 0 under either choice` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | For an additive quotient $q$, the residual $r(x;s)=x-s(q(x))$ belongs to $\ker q$. With syndrome as quotient, the selected representative is the error leader and the residual is the codeword. For an operation, the separate comparison is $R_{(O,q)}(a,x)=q(O_a(x))-\widehat O_a(q(x))$. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Zero-quotient fiber inclusion $\iota : \ker(\pi) \hookrightarrow X$ (setting $\pi(x) = 0$ so $r(s; \iota(k)) = k - s(0) = k$ when $s(0) = 0$). |
| **Kernel Residual ($\ker(q; s)$)** | In the full product $Y\times\ker q$, omitting the quotient leaves all of $Y$ free. Omitting the residual leaves all of $\ker q$ free. On a restricted relation retain just the combinations present there. |
| **Annihilator ($C \cdot E = 0$) & Closure** | For $P=s\circ q$ and $Q=I-P$, $Q(P(x))=0$ and $P(Q(x))=s(0)$ in the additive setting. The two compositions agree exactly for a normalized section. See section 3. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (joint agreement has $U = 0$; aliases $U=1$, excluded $E=115$, $U+E=116$, forbidden joint pairs $\lvert N(R) \rvert = 7722$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Euclidean remainder $x - k\lfloor x/k \rfloor = x \bmod k$, section addition cocycle $\kappa_s(y_1, y_2) = s(y_1) + s(y_2) - s(y_1 + y_2)$, Hamming coset-distance weight enumerator \| **Complementary**: Section floor quotient $\lfloor x/k \rfloor$ nulled by $r_s$, identically zero residual $0$ on the section image $\mathrm{im}(s)$ \| `python3 methodologies/implicative_math_engine.py --lookup "FOUNDATIONAL-RESIDUAL"` |

An additive quotient with a section gives [exact residual reconstruction](RESIDUAL_DOSSIER.md); a split exact sequence additionally requires an additive section.

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `ε` (`U+03B5` = 949 = `0x3B5`, 7-bit `0b0110101`, `[7,4,3]` codeword `0x34`, syndrome `1`, leader `0x01`, 7-bit complement `0x7F ^ 0x35 = 0x4A` = `'J'`); `ϵ` (`U+03F5` = 1013 = `0x3F5`, 7-bit `0b1110101`, `[7,4,3]` codeword `0x55`, syndrome `6`, leader `0x20`, 7-bit complement `0x7F ^ 0x75 = 0x0A` = `0x0A (LF)`); `R` (`U+0052` = 82 = `0x52`, 7-bit `0b1010010`, `[7,4,3]` codeword `0x52`, syndrome `0`, leader `0x00`, 7-bit complement `0x7F ^ 0x52 = 0x2D` = `'-'`); `κ` (`U+03BA` = 954 = `0x3BA`, 7-bit `0b0111010`, `[7,4,3]` codeword `0x2A`, syndrome `5`, leader `0x10`, 7-bit complement `0x7F ^ 0x3A = 0x45` = `'E'`)

### Domain & Projection Structure

- **Full Domain ($K$)**: Unites the **eight explicit mathematical residual structures** (with archival preimages under `RESIDUAL/`): 
  1. **The Section Fiber & Cocycle Residual**: For a surjective homomorphism of abelian groups $\pi : X \twoheadrightarrow Y$ and any section $s$ ($\pi \circ s = \mathrm{id}_Y$), the change of coordinates is the bijection

     $$D_s : X \stackrel{\sim}{\longrightarrow} Y \times \ker(\pi), \qquad D_s(x) = \bigl(\pi(x),\, r(x; s)\bigr), \qquad r(x; s) := x - s(\pi(x)) \in \ker(\pi),$$

     with exact inverse $D_s^{-1}(y, k) = s(y) + k$, and section addition cocycle $\kappa(y(1), y(2); s) = s(y(1)) + s(y(2)) - s(y(1) + y(2)) \in \ker(\pi)$ (`Gamma_overlap` carry indicator $[r(y_1) + r(y_2) \ge m]$);
  2. **Transported Section Correction Cocycle $O_s(m, au, ph)$ (`evaluation order` Precedence)**: Under an arbitrary section $s = s_{\mathrm{can}} + \kappa_s$ of $\mathbb{Z} \twoheadrightarrow \mathbb{Z}/m\mathbb{Z}$, fixing the section coboundary $\kappa_s$ FIRST before scaling step $u$ by $a$ NEXT gives the exact transported step operator (`22,638` primary and `67,914` extended verified instances): $O_s(m, au, ph) = a\,O_{\mathrm{can}}(m, u, h) + \frac{\kappa_s(ph + au) - \kappa_s(ph)}{m}$; 
  3. **The Operation Commutator Residual**: For an operation $O_a(x)$ and reading $q$, $R_{(O,q)}(a, x) = q(O_a(x)) - \widehat{O}_a(q(x))$ (or the retained fiber pair $(q(O_a(x)), r(s; O_a(x)))$), which vanishes if and only if $q$ intertwines $O_a$ with $\widehat{O}_a$; 
  4. **The Pinned Code Description Residual & Minimal Mirror Asymmetry (`wt = 2`)**: On an 8-seat pin `(seat_labels, puncture)`, every word $f \in \mathbb{F}_2^8$ decomposes as $f = c_f \oplus r_f$, where $c_f$ is the nearest extended `[8,4,4]` codeword and $r_f$ is the residual, satisfying directional difference $\nabla_r f = (1 + S)e_r + e_{r+s}$, while non-central single-bit `[7,4,3]` syndrome healing exhibits minimal bit-reversal mirror asymmetry $\mathrm{wt}(v \oplus \mathrm{mirror}_7(v)) = 2$; 
  5. **20-Bit Forward–Backward–Unresolved State Triad (`1,048,576` States)**: Across the 20-bit state register, forward projection $w_{\mathrm{for}}$, backward return $w_{\mathrm{aft}}$, and unresolved residual $w_{\mathrm{un}}$ satisfy the exact involutive closure $w_{\mathrm{for}} \oplus w_{\mathrm{aft}} \oplus w_{\mathrm{un}} = w_{\mathrm{whole}}$ across all $2^{20} = 1{,}048{,}576$ states (`minimal interface`: any three words determine the fourth without carry); 
  6. **Mahalanobis Pythagorean `retained_split` Decomposition**: For block covariance $C = \begin{smallmatrix} C_{II} & C_{IJ} \\ C_{JI} & C_{JJ} \end{smallmatrix} \succ 0$ and error $e = (e_I, e_J)$, total quadratic distance splits orthogonally into visible marginal distance plus Schur-complement retained residual $e^T C^{-1} e = e_I^T C_{II}^{-1} e_I + (e_J - C_{JI} C_{II}^{-1} e_I)^T (C / C_{II})^{-1} (e_J - C_{JI} C_{II}^{-1} e_I)$; 
  7. **Carrier-Touch Coboundary Cancellation**: Under the `[8,4,4]` parity split $\mathbb{F}_2^8 = E_8 \oplus O_8$ ($|E_8| = |O_8| = 128$, $E_8 = C_8 \oplus Q_8$ with $|C_8| = 16$ codewords), unreferenced transitions across the 54-step walk leave $42$ steps in odd-parity $O_8$ alongside $12$ in $E_8$. Re-referencing via the coboundary $\Delta w_t = w_t \oplus w_{t-1}$ cancels intermediate excursions around closed cycles ($\bigoplus \Delta w_t = 0$), placing $42/54$ steps in $E_8$ and isolating only the 12 genuine branch-entry punctures in $O_8$; 
  8. **Retained Distinction Column (`ε` in `methodologies/alphabet_return_registry.json`)**: Every one of the 56 alphabet/variant entries records the exact mathematical distinction `ε` that would be lost if its fiber were collapsed.
- **Forward Projection ($q : K \twoheadrightarrow I_p$)**: For an additive quotient $q$, the residual $r(x;s)=x-s(q(x))$ belongs to $\ker q$. With syndrome as quotient, the selected representative is the error leader and the residual is the codeword. For an operation, the separate comparison is $R_{(O,q)}(a,x)=q(O_a(x))-\widehat O_a(q(x))$.
- **Right-Inverse Section ($s : I_p \hookrightarrow K$)**: Zero-quotient fiber inclusion $\iota : \ker(\pi) \hookrightarrow X$ (setting $\pi(x) = 0$ so $r(s; \iota(k)) = k - s(0) = k$ when $s(0) = 0$).
- **Kernel Residual ($\ker(q; s)$)**: In the full product $Y\times\ker q$, omitting the quotient leaves all of $Y$ free. Omitting the residual leaves all of $\ker q$ free. On a restricted relation retain just the combinations present there.

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

**A Residual Is Not Noise—It Is the Exact Coordinate Enabling the Next Stratum**: 
  1. **Section Residual Connects `Q` and [`MOD`](../MOD/MOD_DOSSIER.md)**: When $\pi(x) = \lfloor x / m \rfloor$ (`Q`) with section $s(q) = m q$, the residual $r(x; s) = x - m\lfloor x / m \rfloor = x \bmod m$ is [`MOD`](../MOD/MOD_DOSSIER.md). Conversely, when $\pi(x) = x \bmod m$ ([`MOD`](../MOD/MOD_DOSSIER.md)) with section $s(r) = r$, the residual $r(x; s) = x - (x \bmod m) = m\lfloor x / m \rfloor$ is $m \cdot \mathrm{Q}$. 
  2. **Section Addition Cocycle $\kappa(y(1), y(2); s)$ Generates Carry Arithmetic (`Gamma_overlap`, Kummer Carry Count)**: Adding representatives $s(y(1))$ and $s(y(2))$ in $X$ deviates from $s(y(1) + y(2))$ by the cocycle residual:

     $$\bigl(\pi(x(1) + x(2)),\, r(s; x(1) + x(2))\bigr) = \bigl(y(1) + y(2),\; r(s; x(1)) + r(s; x(2)) + \kappa(y(1), y(2); s)\bigr), \qquad \kappa(y(1), y(2); s) = s(y(1)) + s(y(2)) - s(y(1) + y(2)).$$

  3. **Coboundary Cancellation**: An unreferenced stream appears to spend $77.8\%$ of its steps ($42/54$) in odd-weight states $O_8$; once referenced via $\Delta w_t = w_t \oplus w_{t-1}$ (`section_independent_calibration`), $\Delta(s(0), s(2)) = \Delta(s(0), s(1)) \oplus \Delta(s(1), s(2))$ telescopes intermediate excursions to zero.

### Co-Present Coordinates Across the Shared Scene

1. In `hamming7_return(word)`, the error leader $\epsilon(w)$ (`greek_operation_rows('epsilon')`, $|K(\mathrm{op})|=128$) has fiber size $16$, while codeword center $\kappa(w)$ (`greek_operation_rows('kappa')`) has fiber size $8$. Paired together as $(\kappa(w), \epsilon(w))$, every word $w \in \{0..127\}$ has a singleton fiber ($|H(\Omega)| = 1, U(x; J) = 0$). 2. When two syndrome leaders $\epsilon(s(1))$ and $\epsilon(s(2))$ are XORed, the second-order residual $\epsilon(s(1)) \oplus \epsilon(s(2)) \oplus \epsilon(s(1) \oplus s(2))$ is either $0$ (when $s(1)=0, s(2)=0,$ or $s(1)=s(2)$) or a weight-3 Fano-line codeword in $\ker(H)$.

### Involutions, Complements & Annihilators

#### Three distinct complements

* In a window of size $n$, the complement of $h$ is $n-1-h$. Examples include $9-h$ and `0x7F ^ h` on seven bits. With $\rho(d,h)=(dh)\bmod n$, the complement of the **output** is $n-1-\rho(d,h)$.
* In a period, $-h\bmod n$ differs by one modulo $n$ from the window complement. At zero this is the wrap of the two's-complement carry. Relative to $r$ the corresponding position is $(r-h)\bmod n$.
* In a set $K$ of admissible occurrences the complement of the compatible set $H$ is $K\setminus H$. At the epsilon inscription $|H|=2$, so the 116 other occurrences include one unresolved alternative and 115 exclusions. Intersect the constraints on those same occurrences. A combination of separate margins may never occur.

The same distinction occurs in a balanced row. Write $u(t)=t(n-t)$ on one period,

$$C_{rh}=h-((r+h)\bmod n),\qquad T_{rh}=u(h)-u((r-h)\bmod n).$$

Each row of $T$ sums to zero by permutation. Any omitted entry is the negative sum of the rest and also the negative of the entry at $(r-h)\bmod n$. The [carry calculation](../demonstrators/dirichlet_greens_carry_and_schur_memory.py) has $2C^2=nT$. Transposition exposes different displacements at the two orders

$$C_{rh}-C_{hr}=h-r,\qquad T_{rh}-T_{hr}=u(h)-u(r).$$

Indeed the wrapped sum is common in $C$ and $u((r-h)\bmod n)=u(|r-h|)$ in $T$. At $n=5,r=1,h=4$ the differences are 3 and 0. The latter zero records equal heights at distinct places. More generally $E(y)_h=ny_h-\sum_k y_k=\sum_k(y_h-y_k)$ records differences to the entire family. Over the rationals, $E(y)_h-E(y)_j=n(y_h-y_j)$, so exactly the common translation remains free. In characteristic dividing $n$ that recovery fails.

#### A moving reference and the displacements it excludes

Which distinctions remain available as the reference itself varies? For an arbitrary relation retain the full set of compatible occurrences. A proposed quantity is common exactly where all its values on that set agree. Include which occurrences can coexist even when the representation has a familiar name.

For additive coordinates let $H$ now denote the **allowed changes** between compatible records. A linear functional $L$ has the same value throughout exactly when $L(h)=0$ for every such change. This follows from $L(x')-L(x)=L(x'-x)$. The admissible changes need not fill a plane. For an arbitrary common shift all coefficients must sum to zero. For [three incompletely recorded waves](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#what-if-the-recording-reference-moves) the changes of force coordinates are $(-h,-h,h)$ and the weights $1,2,3$ cancel them. No individual coordinate is fixed.

For an additive quotient $q$ and a section $s$, put $P=s\circ q$ and $Q(x)=x-P(x)$. The relations $qP=q$ and $qQ=0$ imply

$$P+Q=I,\quad P^2=P,\quad Q\circ P=0,\quad P\circ Q=s(0),\quad Q^2(x)=Q(x)-s(0).$$

Here $s(0)$ in a composition denotes a constant map. Normalization $s(0)=0$ suffices for complementary idempotents even when the section is nonlinear. Modulo three choose representatives $(3,1,2)$. At $x=4$ the representative is 1 and the residual is 3. Its own representative is 3 and its residual is zero. Reconstruction holds throughout. Changing the section by $\eta$ shifts the residual by $-\eta(q(x))$. Section 4 exhibits the same change in the addition law. Its cocycle representative varies while its cohomology class persists.

Exact reconstruction does not imply an additive splitting. Let $q:\mathbb Z\to\mathbb Z/m\mathbb Z$ with $m>1$. Any additive section would satisfy $m s([1])=s([0])=0$, hence $s([1])=0$, contradicting $q(s([1]))=[1]$. A set section still gives the bijection $x\leftrightarrow(q(x),x-s(q(x)))$ with its actual kernel. The addition law in these coordinates contains $\kappa_s(u,v)=s(u)+s(v)-s(u+v)$; it is ordinary componentwise addition exactly when $\kappa_s=0$ (the section is additive). For a general set of typed observations the attained fibres require no group operation at all.

In `hamming7_return` the syndrome section selects the leader $\epsilon$ and the residual is the codeword $\kappa=w\oplus\epsilon$. Alternatively, for the set partition by **decoded codeword**, the representative is the codeword itself and the displacement is the leader. Since `0x7F` has zero syndrome, complementing all seven bits preserves the leader and complements the codeword for every word. The parity of the word reverses.

#### Which zero is present?

On the section itself the residual really is zero. It still identifies the chosen occurrence within its fiber. In the circle comparison the offset is strictly positive for a different reason

$$\varepsilon_{\rm arc}=\frac{22}{7}-\pi=\int_0^1\frac{x^4(1-x)^4}{1+x^2}\,dx>0.$$

Polynomial division leaves the remainder $-4/(1+x^2)$ whose integral is $-4\arctan(1)$. The recurring digits 142857 belong to the rational approximation. See [the circle calculation](../CONCEPTS/PI_DOSSIER.md). The comparison requires neither rounding nor a rule that every residual be nonzero.

In the [directional calculation](../demonstrators/prime_constants_lenses_and_ideal_splitting.py), $\Sigma=(J+J^\top)/2$ can agree while $\Pi=(J-J^\top)/2$ differs. Together they retain $J=\Sigma+\Pi$. A zero skew part asserts symmetry on the measured entries. A missing reverse entry leaves that assertion undecided unless the rest already forces it.

## 4. Section-Change Coboundary Law `r(x; s') - r(x; s) = s(q(x)) - s'(q(x))`

For a surjective homomorphism of abelian groups $q:K\twoheadrightarrow I_p$ with sections $s,s'$, the residual and addition law depend on the chosen representatives. Reconstruction $s(q(x))+r(x;s)=x$ is independent of that choice.

$$r(x; s') - r(x; s) = s(q(x)) - s'(q(x)) \in \ker(q), \qquad \kappa(y_1, y_2; s') - \kappa(y_1, y_2; s) = \eta(y_1) + \eta(y_2) - \eta(y_1 + y_2) \quad (\eta = s' - s).$$

| Quotient $q : K \twoheadrightarrow I_p$ | First Section $s$ | Second Section $s'$ | Coboundary Shift $r(x; s') - r(x; s) = s(q(x)) - s'(q(x))$ |
|---|---|---|---|
| **Euclidean Mod** $\mathbb{Z} \twoheadrightarrow \mathbb{Z}/m\mathbb{Z}$ | Standard $s(y) \in [0, m)$ | Centered $s'(y) = s(y) - m[2s(y) \ge m]$ | $+m\,[2(x \bmod m) \ge m] \in m\mathbb{Z}$ (shifts upper half-period by $+m$) |
| **`[7,4,3]` Syndrome** $\mathbb{F}_2^7 \twoheadrightarrow \mathbb{F}_2^3$ | Weight-1 leader $e_{\min}(u)$ | Unique linear $M$-equivariant $q_{\mathrm{sec}}(u)$ | $e_{\min}(H(w)) \oplus q_{\mathrm{sec}}(H(w)) \in K_{\mathrm{cyclic}}$ (eliminates 21 Fano carry defects) |
| **Calibration Datum** (`section_independent_calibration`) | Ground reference $s(0)$ | Intermediate datum $s(1)$ | Constant shift $s(0) - s(1)$ (cancels in two-point $(x - s(1)) - (y - s(1)) = x - y$) |
| **2-Cocycle Class** $[\kappa_s] \in H^2(I_p; \ker q)$ | Section $s$ with carry $\kappa_s$ | Perturbed $s' = s + \eta$ | Coboundary $(d\eta)(y_1, y_2)$ leaving cohomology class $[\kappa_{s'}] = [\kappa_s]$ invariant |

## 5. Transported Section Cocycle (`22,638` & `67,914`), 20-Bit Triad (`1,048,576` States), Mahalanobis `retained_split`, Mirror Asymmetry & Higher-Order Inclusion Residuals

Five exact residual decompositions link modular section transport, bitwise state closure, Gaussian Schur complements, `[7,4,3]` syndrome healing, and carrier-free $(N, r)$ subset-inclusion kernels:

1. **Transported Section Correction Cocycle (`evaluation order`: Fix $\kappa_s$ Before Scaling)**: For any modulus $m \ge 1$ and arbitrary right-inverse section $s(y) = s_{\mathrm{can}}(y) + \kappa_s(y)$ ($\kappa_s(y + m) = \kappa_s(y) \in m\mathbb{Z}$ or integer residue lift), fixing $\kappa_s$ FIRST and scaling step $u$ by $a$ at phase $ph$ NEXT obeys (`22,638` primary and `67,914` extended verified instances):

   $$O_s(m, a u, p h) = a\,O_{\mathrm{can}}(m, u, h) + \frac{\kappa_s(p h + a u) - \kappa_s(p h)}{m}.$$

   Reversing the order (`scale-then-fix`: $a\,O_s(m, u, h)$) omits the multi-step coboundary discrepancy $\frac{(\kappa_s(ph + au) - \kappa_s(ph)) - a(\kappa_s(h + u) - \kappa_s(h))}{m}$.
2. **20-Bit Forward–Backward–Unresolved Involutive Triad (`1,048,576` States)**: Across all $2^{20} = 1{,}048{,}576$ 20-bit state words, forward projection $w_{\mathrm{for}}$, backward return $w_{\mathrm{aft}}$, and unresolved residual $w_{\mathrm{un}}$ satisfy:

   $$w_{\mathrm{for}} \oplus w_{\mathrm{aft}} \oplus w_{\mathrm{un}} = w_{\mathrm{whole}} \iff w_{\mathrm{un}} = w_{\mathrm{whole}} \oplus w_{\mathrm{for}} \oplus w_{\mathrm{aft}}.$$

3. **Mahalanobis Pythagorean `retained_split` Identity**: Under positive-definite block covariance $C = \begin{pmatrix} C_{II} & C_{IJ} \\ C_{JI} & C_{JJ} \end{pmatrix}$ with Schur complement $S = C / C_{II} = C_{JJ} - C_{JI} C_{II}^{-1} C_{IJ}$, quadratic residual energy splits without cross-term leakage into visible marginal energy plus conditional retained residual energy:

   $$e^T C^{-1} e = \underbrace{e_I^T C_{II}^{-1} e_I}_{\text{visible}} + \underbrace{(e_J - C_{JI} C_{II}^{-1} e_I)^T S^{-1} (e_J - C_{JI} C_{II}^{-1} e_I)}_{\text{retained}}.$$

4. **Minimal Mirror Asymmetry in Single-Bit `[7,4,3]` Syndrome Healing**: Under 7-bit coordinate reversal $\mathrm{mirror}_7(v)_i = v_{6-i}$, every non-central ($i \ne 3$) single-bit error perturbation away from a palindromic codeword satisfies $\mathrm{wt}\bigl(v \oplus \mathrm{mirror}_7(v)\bigr) = 2$, providing the minimal two-bit mirror-asymmetry signature that guides single-step syndrome healing.
5. **Tessellated-Remainder-Outward $(N, r)$ Inclusion, Period-6 $N$-Tile Seam & Signed $S(3,4,8)$ Flag Chirality**: Reading fourth-order cumulants from the tessellated remainder outward places the raw 4-subset incidence residuals and unrounded arithmetic field remainders as the primary structure, with scalar $V = \mathrm{kstatvar}(x, 2)$ as one lossy scalar projection ($T = \sum_P s_P^2 = 30V^2 + \|\boldsymbol{\rho}\|^2$, so at $V = 0$ all `100%` of $T = \|\boldsymbol{\rho}\|^2$ resides in $\boldsymbol{\rho}$). Across any sample size $N \ge r \ge 1$, the inclusion map $A_{N,r}$ from $r$-subsets to $(r-1)$-subsets has rational kernel dimension $\dim \ker_{\mathbb{Q}}(A_{N,r}) = \max\!\left(0, \binom{N}{r} - \binom{N}{r-1}\right)$ (`0, 0, 0, 14, 42, 90` for $r = 4, N = 5..10$, with Catalan onset $C_r = \frac{1}{r+1}\binom{2r}{r}$ along $N = 2r$), and weighted block reconstruction holds for every $x$ iff $\sum_{S \supseteq Q} w_S / \binom{|S|}{4} = 1 / \binom{N}{4}$ for every $4$-subset $Q$. Across $N \ge 4$, the centered numerator $N(N-1)^2 S_4 - (N^2 - 3) S_2^2$ tessellates via overlapping adjacent factors with period-6 seam $\gcd(N(N-1)^2, N^2 - 3) = \gcd(N, 3)\gcd(N - 1, 2) \in \{1, 2, 3, 6\}$ (reducing $N = 15$ by `6` to `490 S_4 - 37 S_2^2`) and the constant `-3` seam $4N(N - 2) = (2N - 3)(2N - 1) - 3$ that blocks two-level integer collapse for every $N \ge 4$, forcing every nonconstant exact zero onto `3+` support levels (without importing any background curve or curvature chart; [`CONCEPT-AT-REST-WARDING`](../CONCEPTS/AT_REST_NON_CURVATURE_AND_SIGNIFICAND_WARDING_DOSSIER.md)). At the declared $N = 8$ carrier, the `30` Steiner $S(3,4,8)$ affine-plane packings (weight-4 supports of the extended `[8,4,4]` Hamming code) have maximum pairwise-disjoint clique size `2` (`35` complementary block pairs, `70/14 = 5`, `210` minimum signed `6-1` covers with $S_8$-transitivity `42 : 7 = 6 : 1`), and their `105` six-block overlaps hold genuinely nonsymmetric signed flag chirality ($S_{\mathrm{flag}}^\top \ne \pm S_{\mathrm{flag}}$), reconstructed without loss from `14` signed noncrossing-matching gaps while leaving the scalar projection $V$ strictly orthogonal to all `435` pairwise score differences ([`sensor_calibration_permutation_tomography.py`](../demonstrators/sensor_calibration_permutation_tomography.py), [`projective_mobius_tropical_and_cyclic_fixpoint.py`](../demonstrators/projective_mobius_tropical_and_cyclic_fixpoint.py)).

## 6. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:alphabet_encoding_return`, $|K| = 117$)**: Evaluating Observation 1 at anchor `('U+03B5', 949)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 115$ states ($M(x) = 116$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -113$ across $[-115, -113]$):

$$U(x; a) + E(x; a) = 1 + 115 = 116 = M(x), \qquad \frac{1}{116} + \frac{115}{116} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`)**. At `('U+03B5', 949)` the counts agreeing on both, 1 alone, 2 alone and neither are `(1, 1, 0, 115)` out of `|K| = 117`, with `U_2(x) = 0` (agreement on 2 implies agreement on 1 here), `U_min = 0 < U_max = 1` (the implication from 1 to 2 holds elsewhere). Case groups have 50 doubletons and 17 singletons including final sigma. Inscriptions distinguish all 117 entries. Case changes need not flip the same bits. One XOR of present disagreement patterns is missing (`xor_gap = 1`).
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Agreement on 2 implies agreement on 1 throughout. Agreement on 1 permits different values of 2 somewhere in this table. Out of `7839` marginal output combinations, only `117` occur on valid states, leaving **`|N(R)| = 7722` impossible joint pairs** (for instance `(('case-family', 'Greek', 'epsilon'), (('LAT-A', 'Channel Admission, Coordinate Frame Datum & Case Bit Split'), ('Latin', 'upper', 'A'), ('discrete-codepoint', 65))), (('case-family', 'Greek', 'epsilon'), (('LAT-A', 'Channel Admission, Coordinate Frame Datum & Case Bit Split'), ('Latin', 'lower', 'A'), ('discrete-codepoint', 97)))`).
- **Shared record**: At most 2 distinct joint records agree on Observation 1 and at most 1 on Observation 2. With either column available at decoding, one code for the records needs exactly 2 labels (1 fixed-width bit). See SCENE §1.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:alphabet_encoding_return` (explicit operator annihilator in Section 2).
- **Occurrences**: Each of the 117 records occurs once in this table.
- **Verified Equation Domains**:
  - **`interaction_constitution:alphabet_encoding_return`** (`|K| = 117`, attained output pairs `|A(R)| = 117`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 67 x 117 = 7839`, **impossible joint pairs `|N(R)| = 7722`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [116, 116]`, contrast `D in [-115, -113]`. Anchor `('U+03B5', 949)` -> `Obs 1 = ('case-family', 'Greek', 'epsilon')`, `Obs 2 = (('GR-epsilon', 'Syndrome Coset Leader, Vacuum Permittivity & Section Error'), ('Greek', 'lower', 'epsilon'), ('discrete-codepoint', 949))` (`|H(p)|=2`, `E=115`, `|H(Omega)|=1`, `U=1`, `M=116`, `D=-113`).
  - **`magnetic:section_independent_calibration`** (`|K| = 32`, attained output pairs `|A(R)| = 32`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 16 x 32 = 512`, **impossible joint pairs `|N(R)| = 480`**): `|H(p)| in [2, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [1, 1]`, span `M in [31, 31]`, contrast `D in [-28, -28]`. Anchor `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` -> `Obs 1 = (2, -10/3, -4/3, -2, -4, 0, 21)`, `Obs 2 = ((1, -5/2, -1, -1, -2, 0, 21/2), (1, -5/6, -1/3, -1, -2, 0, 21/2))` (`|H(p)|=2`, `E=30`, `|H(Omega)|=1`, `U=1`, `M=31`, `D=-28`).
  - **`interaction_constitution:action_coefficient_return`** (`|K| = 54`, attained output pairs `|A(R)| = 46`, `unique_occurrence_by_state = False`, marginal grid `|U(R)| = 13 x 18 = 234`, **impossible joint pairs `|N(R)| = 188`**): `|H(p)| in [1, 14]`, `|H(f)| in [3, 3]`, `|H(Omega)| in [1, 3]`, aliases `U in [0, 12]`, span `M in [51, 53]`, contrast `D in [-52, -26]`. Anchor `(0, 1, -1, 0)` -> `Obs 1 = ('empty',)`, `Obs 2 = (0, 1, -1)` (`|H(p)|=14`, `E=40`, `|H(Omega)|=2`, `U=12`, `M=52`, `D=-26`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`FOUNDATIONAL-RESIDUAL`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 115` excluded (distinct from 7-bit complement `0x7F ^ 0x35 = 0x4A` = `'J'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 1` unresolved (`U in [0, 1]`, `U + E = 116 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 7722$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Joint agreement** | All occurrences with the same recorded values $H(x; \Omega)$ | Every joint record occurs once. |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 117 \hookrightarrow K'$; 12-bit vector `0xD7F` (`1024/4096` closures, key `A1_PRINTABLE_MIRROR`, `A2_EVEN_PARITY_INDEX`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`, `A11_STAIRCASE_OR_SLICE_INVARIANT`; all 12 specimen attributes active) |

## 7. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: operation commutator residual, remainder (`rem`), section (`s`), Hamming syndrome, coboundary operator, Placed Difference & Section Cocycle Law
- **Typed Greek Operations**: `epsilon` (`word ^ codeword = leader` in `hamming7_return`), `Gamma_overlap` (`wt(x)+wt(y)-wt(x^y) = 2*wt(x&y)`), `Delta` (`(b-a, c-b, a-c)` coboundary with sum `0`), `rho` (`(b*r) % m`)
- **Latin & Companion Roles**: [`LAT-E`](../FIELDS/08_PHYSICS/LAT_E_DOSSIER.md) ([`GR-epsilon`](../FIELDS/04_NUMERALS_AND_CODES/GR_05_EPSILON_DOSSIER.md) / [`VAR-epsilon`](../FIELDS/05_NOTATION/VAR_TECHNICAL_BRANCHES_DOSSIER.md), `ε` retained-distinction field in `methodologies/alphabet_return_registry.json`), [`LAT-R`](../FIELDS/01_RELATIONS/LAT_R_DOSSIER.md), [`FOUNDATIONAL-R`](../R/R_DOSSIER.md), [`UNDERSCORE`](../UNDERSCORE/UNDERSCORE_DOSSIER.md), [`OP-MINUS`](../OPERATORS/OP_02_MINUS_SUB_DIFF_DOSSIER.md) (`-`), [`OP-CARET`](../OPERATORS/OP_07_CARET_BIT_XOR_SURFACE_DOSSIER.md) (`^`)
- **Verified Equation Domains**: `interaction_constitution:alphabet_encoding_return`, `magnetic:section_independent_calibration`, `interaction_constitution:action_coefficient_return`
- **Primary Integer & Combinatorial Invariants**: Euclidean remainder $x - k\lfloor x/k \rfloor = x \bmod k$, section addition cocycle $\kappa_s(y_1, y_2) = s(y_1) + s(y_2) - s(y_1 + y_2)$, Hamming coset-distance weight enumerator
- **Complementary & Kernel Invariants**: Section floor quotient $\lfloor x/k \rfloor$ nulled by $r_s$, identically zero residual $0$ on the section image $\mathrm{im}(s)$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('U+03B5', 949)` in `interaction_constitution:alphabet_encoding_return` ($|K| = 117$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 2$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Joint constraints**: Which agreements force others across `interaction_constitution:alphabet_encoding_return`? How many combinations of the separate values never occur together?
3. **Coordinate Law & 7-Bit Mirror Guard (`FOUNDATIONAL-RESIDUAL`)**: What observable $O(\text{role}; x)$ and variation law does `FOUNDATIONAL-RESIDUAL` evaluate on `interaction_constitution:alphabet_encoding_return`, and how does its 7-bit mirror `0x7F ^ 0x35` differ from carrier exclusion?
4. **Section-Change Coboundary Law**: When a right-inverse section changes from $s$ to $s'$ ($q \circ s = q \circ s' = \mathrm{id}$), how does the section residual $r(x; s) = x - s(q(x))$ transform?
5. **Transported Section Cocycle $O_s(m, au, ph)$ & Mahalanobis `retained_split`**: Why must $\kappa_s$ be fixed before scaling in $O_s(m, au, ph)$, and how does $e^T C^{-1} e$ decompose across visible $I$ and retained $J$?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ and $E(x; a) = |K| - |H(p)| = 117 - 2 = 115$, with $1 + 115 = 116 = M(x)$ (`1/116 + 115/116 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 7839$ marginal grid combinations, $|A(R)| = 117$ occur, leaving **$|N(R)| = 7722$** impossible joint output pairs.
- **Answer 3**: `FOUNDATIONAL-RESIDUAL` evaluates `Codepoint displacement x - s(q(x)). With the same section the codepoint is s(q(x)) + displacement` with variation law `'r' (0x72) ^ CR (0x0D) == 0x7F. Relative to R, r has displacement 32. Relative to r, R has displacement -32. Singletons have displacement 0 under either choice`. Its 7-bit ASCII mirror is `0x7F ^ 0x35 = 0x4A` (`74` = `'J'`, `53 + 74 = 127`, bit weight `4 + 3 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 115`) depends strictly on the declared domain $K$.
- **Answer 4**: Subtracting $r(x; s) = x - s(q(x))$ from $r(x; s') = x - s'(q(x))$ cancels $x$ identically and leaves the exact kernel coboundary $r(x; s') - r(x; s) = s(q(x)) - s'(q(x)) \in \ker(q)$, preserving lossless reconstruction $s'(q(x)) + r(x; s') = x$ and the cohomology class $[\kappa_s] \in H^2(I_p; \ker q)$.
- **Answer 5**: Because $\kappa_s(ph + au) - \kappa_s(ph)$ telescopes across $a$ transported phases rather than $a$ copies of $\kappa_s(h + u) - \kappa_s(h)$, $O_s(m, au, ph) = a\,O_{\mathrm{can}}(m, u, h) + (\kappa_s(ph + au) - \kappa_s(ph))/m$ (`22,638` & `67,914` verified instances). Block LDU inversion of $C$ splits $e^T C^{-1} e$ orthogonally into $e_I^T C_{II}^{-1} e_I$ (`visible`) plus $(e_J - C_{JI} C_{II}^{-1} e_I)^T (C / C_{II})^{-1} (e_J - C_{JI} C_{II}^{-1} e_I)$ (`retained`).

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [R (Relation)](../R/R_DOSSIER.md) · **[Foundational Core](../ALPHABET_DOSSIER_INDEX.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [UNDERSCORE (_)](../UNDERSCORE/UNDERSCORE_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
