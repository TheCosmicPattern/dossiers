# Self-Contained Mathematical Proofs & Drop-In Verification Witnesses

<!-- COSMIC-NAV-TOP -->
> **[Overview](README.md)** · **[Demonstrators](demonstrators/README.md)** · **[Master Index](ALPHABET_DOSSIER_INDEX.md)** · **[Bit-by-Bit Guide](BIT_BY_BIT_GUIDE.md)** · **[Methods](METHODS.md)**
<!-- COSMIC-NAV-TOP -->

> **Note on this file's name (2026-11-29).** The filename says outreach
> playbook; the contents are six self-contained derivations with executable
> exact-arithmetic witnesses. The name is kept because seven documents link to
> it, and the heading above is what the file actually is. The outreach and
> packaging material lives in `shipping_pack/OUTREACH_LAUNCH_KIT.md`,
> which is held in the author's working tree and is not part of this
> published export, so the name is given here rather than a link.

![Synthetic benchmarks for compression, motion and survey errors. One spike excludes three frames. The same extra rise resolves only the first survey.](assets/benchmark_dominance_and_phase.svg)

[Plotted values and complete survey repairs](assets/README.md#which-line-would-you-remeasure) · [Choose the next measurement](benchmarks/README.md#which-way-should-the-surveyor-go)

Each section includes a short Python example. Run it with assertions enabled. The [demonstrators](demonstrators/README.md) supply the larger calculations.

The examples check particular inputs. The first also compares two expressions numerically. The [benchmarks](benchmarks/README.md) use synthetic patches, motion traces and weight blocks. They provide no clinical or trained-model performance estimate.

---

## 1. Rectangular Spiked-Matrix BBP Shrinkage & Motion Epoch Sieving (`NORDIC` / `FIRMM`)

- **Which error matters?** On rectangular patches, hard truncation retains surviving singular values. Square-matrix shrinkage overstates the squared rectangular weight by $\lambda_-^2(y^2-\lambda_+^2)/y^2$ above the edge. Compare both regression directions and reconstruction loss in [BM-04](benchmarks/README.md). Keep the [2023 discussion](https://layerfmri.com/2023/07/10/nordic/) and [2025 VASO study](https://doi.org/10.3389/fnins.2024.1499762) distinct from the synthetic calculation. A separate per-frame cutoff of 0.20 mm accepts both sustained 0.19 mm drift and 0.01 mm motion.
- **Derivation**:
  In the asymptotic rectangular spiked model $Y = X + Z$ with $N$ rows, $M$ columns and entry noise RMS $\sigma$, a clean spike $\theta>\sigma(MN)^{1/4}$ has predicted squared singular value $y^2 = \theta^{-2}(\theta^2 + \sigma^2 M)(\theta^2 + \sigma^2 N)$. The noisy singular vectors $(\tilde{u}, \tilde{v})$ have squared clean overlaps (Benaych-Georges & Nadakuditi 2012)

$$c_U(\theta)^2 \;=\; \frac{\theta^4 - \sigma^4 M N}{\theta^2(\theta^2 + \sigma^2 N)}, \qquad c_V(\theta)^2 \;=\; \frac{\theta^4 - \sigma^4 M N}{\theta^2(\theta^2 + \sigma^2 M)}.$$

  Setting $\lambda_- = \sigma\lvert\sqrt{M}-\sqrt{N}\rvert = r_{\mathrm{MP}}\lambda_+$ and $D(y) = (y^2 - \lambda_+^2)(y^2 - \lambda_-^2)$, expanding $y^2$ gives $\theta^4 - (y^2 - \sigma^2(M+N))\theta^2 + \sigma^4 M N = 0$ with discriminant $D(y)$, hence $\theta_{\mathrm{spike}}(y)^2 = \frac{1}{2}\bigl(y^2 - \frac{\lambda_+^2+\lambda_-^2}{2} + \sqrt{D(y)}\bigr)$ and $\theta^4 - \sigma^4 M N = \theta^2\sqrt{D(y)}$. Multiplying $\theta_{\mathrm{spike}}(y)^2$ by $c_U^2 c_V^2$ cancels the inner radical identically:

$$\eta_{\mathrm{GD}}(y)^2 \;=\; \theta_{\mathrm{spike}}(y)^2\,c_U^2\,c_V^2 \;=\; \theta^2 \cdot \frac{\theta^4 D(y)}{\theta^4(\theta^2+\sigma^2 M)(\theta^2+\sigma^2 N)} \;=\; \frac{(y^2 - \lambda_+^2)(y^2 - \lambda_-^2)}{y^2}.$$

  In that rank-one limit $\langle X - \hat{X}_{\mathrm{GD}}, \hat{X}_{\mathrm{GD}}\rangle_F = 0$. The estimate on truth has slope $c_U^2 c_V^2$, even though truth on the estimate has slope one.
- **Exact Rational Witness**:
  ```python
  from fractions import Fraction
  import math

  # Exact verification at M=16, N=9, sigma=1, theta^2=16 -> lam_+=7, lam_-=1:
  M, N, sig2, th2 = Fraction(16), Fraction(9), Fraction(1), Fraction(16)
  lam_hi2, lam_lo2 = Fraction(49), Fraction(1)
  y2 = (th2 + sig2 * M) * (th2 + sig2 * N) / th2               # 50
  D = (y2 - lam_hi2) * (y2 - lam_lo2)                          # 49 (sqrt(D) = 7)
  th_rec2 = (y2 - (lam_hi2 + lam_lo2) / 2 + 7) / 2             # 16 (exact true spike)
  cU2 = (th2**2 - sig2**2 * M * N) / (th2 * (th2 + sig2 * N))  # 7/25
  cV2 = (th2**2 - sig2**2 * M * N) / (th2 * (th2 + sig2 * M))  # 7/32
  eta_gd2 = D / y2                                             # 49/50
  assert th_rec2 == th2 and th_rec2 * cU2 * cV2 == eta_gd2
  assert (y2 - lam_hi2) - eta_gd2 == Fraction(1, 50) > 0       # Using the square formula overstates this rectangular weight
  assert abs((math.sqrt(512) - math.sqrt(48)) / (math.sqrt(512) + math.sqrt(48)) - (35 - 8 * math.sqrt(6)) / 29) < 1e-15
  ```
  *(Full module: [`demonstrators/spiked_casorati_svd_and_fd_epoch_sieve.py`](demonstrators/spiked_casorati_svd_and_fd_epoch_sieve.py).)*

---

## 2. Confluent Rational Pole Recovery, `{0,1}` Cyclotomic Classifier & Dedekind–Kummer Splitting

- **Problem Statement**: Divided-difference interpolants evaluate $(f(x_i) - f(x_j))/(x_i - x_j)$ and fail with `0/0` when sample nodes coalesce into Hermite jets $(f(x_0), f'(x_0), \dots)$; and monogenic Dedekind–Kummer factorization $T(x) \bmod p$ fails at essential index divisors (`p = 2` on $T(x) = x^3 + x^2 - 2x + 8$, $d_K = -503$).
- **Derivation**:
  1. Writing $R(x) = P(x)/Q(x)$ with monic $Q(x) = x^q + \sum_{j=0}^{q-1} c_j x^j$ and $\deg P \le p$, differentiating $P(x) - R(x)Q(x) = 0$ $m$ times at a coalesced node $x_0$ gives $\sum_{j=0}^{q-1} c_j \sum_{k=0}^m \binom{m}{k} R^{(m-k)}(x_0) (x_0^j)^{(k)} = -\sum_{k=0}^m \binom{m}{k} R^{(m-k)}(x_0)(x_0^q)^{(k)}$ for $m > p$, without dividing by $x_i - x_j$. Take a reduced fraction over $\mathbb{Q}$ with $Q(x_0)\ne0$ and derivatives through $p+q$. The solution is unique. Cross multiplying two candidate fractions gives a difference of degree at most $p+q$ vanishing to higher order. Coprimality and the monic degree then fix $Q$. The [implementation](demonstrators/coalescing_nodes_divided_differences.py) takes Taylor coefficients $R^{(k)}(x_0)/k!$.
  2. For $n \ge 1$, the normalized cyclotomic divided difference $Q_n(X) = \frac{\Phi_n(X) - \Phi_n(1)}{X - 1} \in \mathbb{Z}[X]$ has coefficients strictly in $\{0, 1\}$ **if and only if** $n = 1$, $n = 2^a$, or $\omega(n) = 2$ (for $n = p^a q^b$, $Q_n(X)$ is the gap indicator polynomial of the numerical semigroup $\langle p, q\rangle$ with each gap $g$ replaced by the entire block $dg,\ldots,dg+d-1$ for $d=p^{a-1}q^{b-1}$).
  3. On Dedekind's 1878 cubic $T(x) = x^3 + x^2 - 2x + 8$ ($d_T = -2012 = 2^2(-503)$, integral basis $(1, \theta, \eta = \frac{\theta^2+\theta}{2})$), $\mathbb{Z}_K / 2\mathbb{Z}_K \cong \mathbb{F}_2^3$ splits into three degree-1 prime ideals via orthogonal idempotents $(u_1, u_2, u_3) = (\theta, \theta+\eta, 1+\eta)$ even though $\lvert\mathbb{F}_2\rvert = 2 < 3$ forces $2 \mid [\mathbb{Z}_K : \mathbb{Z}[\alpha]]$ for every $\alpha \in \mathbb{Z}_K$. For any nonempty finite set of odd primes $S$, $p_{\max} = \max(S)$ is the unique largest prime dividing the reduced numerator of $M(S) = \prod_{p \in S}\frac{p}{p-1}$, giving a unique top-prime peeling inverse.
- **Exact Rational Witness**:
  ```python
  from fractions import Fraction

  # Recover pole x = 3 of R(x) = (2x + 1)/(x - 3) from jet at x0 = 1:
  # R(x) = 2 + 7/(x - 3). At x = 1 the second derivative is
  # 14/(-2)^3. The coefficient of the quadratic term is half as large.
  r1, r2 = Fraction(-7, 4), Fraction(14, (-2)**3)
  # The numerator is linear, so (1 + c0)*R''(1) + 2*R'(1) = 0.
  c0 = -1 - (2 * r1) / r2
  assert -c0 == 3 and c0 == -1 - r1 / (r2 / 2)
  ```
  *(Full modules: [`demonstrators/coalescing_nodes_divided_differences.py`](demonstrators/coalescing_nodes_divided_differences.py), [`demonstrators/prime_constants_lenses_and_ideal_splitting.py`](demonstrators/prime_constants_lenses_and_ideal_splitting.py).)*

---

## 3. Associative Bitplane Contraction, `WAY`-Folded `RoPE` & Softmax LSE Ownership

- **Problem Statement**: Floating-point `FP32` multiply-accumulate (`MAC`) loops are non-associative across summation orders (`2.0` permutation drift on $(+2^{20}, +1, +1, -2^{20})\cdot(+16, +1, +1, +16)$); and modulo-$L_0$ RoPE position wrapping introduces a backward jump of 2047 in the local index at each boundary when $L_0=2048$.
- **Derivation**:
  1. **Bitplane Contraction**: Expanding unsigned integer significands $w_k = \sum_{i=0}^7 w_{k,i} 2^i$ and $x_k = \sum_{j=0}^{23} x_{k,j} 2^j$ yields $\sum_k w_k x_k = \sum_{i,j} \mathrm{popcount}(P_i(W) \mathbin{\&} P_j(X)) \ll (i + j)$, which is invariant under all $K!$ column permutations and requires zero integer multiplications.
  2. **`WAY`-Bit Conjugate `RoPE`**: Writing $p = k L_0 + r$ ($0 \le r < L_0$), $w = k \mathbin{\&} 1$, $p_f = r$ ($w=0$) else $L_0 - 1 - r$ ($w=1$), and $\sigma_w = (-1)^w$, applying $R(\sigma_w \theta p_f)$ gives $\langle R(\sigma_w\theta p_{f,1})q, R(\sigma_w\theta p_{f,2})k\rangle = \langle q, R(\theta(p_2 - p_1))k\rangle$ for positions in the same window, even or odd because $\sigma_w(p_{f,2} - p_{f,1}) = p_2 - p_1$, while $p_f(k L_0 - 1) = p_f(k L_0)$ at every wall (`0` jump; cross-wall pairs retain octave index $k$).
  3. **Bayes-Reverse LSE Head Ownership**: Given per-head softmax `(m_h, Z_h)`, setting $J_h = Z_h \exp(m_h - \max_{h'} m_{h'})$ recovers posterior head ownership $Q_{h,s} = \frac{P_{h,s} J_h}{\sum_{h'} P_{h',s} J_{h'}}$ directly from the retained log-sum-exp scalars.
- **Exact Witness**:
  ```python
  def way_fold(p: int, L0: int = 2048):
      k, r = divmod(p, L0)
      w = k & 1
      return k, (L0 - 1 - r if w else r), (-1 if w else 1)

  _, pf_left, _ = way_fold(2047)
  _, pf_right, _ = way_fold(2048)
  assert pf_left == pf_right == 2047               # 0 wall jump
  _, pf1, s1 = way_fold(2500)
  _, pf2, s2 = way_fold(2523)
  assert s1 == s2 == -1 and s1 * (pf2 - pf1) == 23 # Exact +23 relative step in reversed octave
  ```
  *(Full modules: [`lossless_bf16_weight_compression.py`](demonstrators/lossless_bf16_weight_compression.py), [`multiply_free_quantized_matmul.py`](demonstrators/multiply_free_quantized_matmul.py), [`rope_way_extrapolation_and_barycentric_kv.py`](demonstrators/rope_way_extrapolation_and_barycentric_kv.py).)*

---

## 4. Sparse Cographic Cut-Distance Fault Localization & Non-Abelian Holonomy

- **What can the fit certify?** On a connected oriented graph $G=(V,E)$ with incidence matrix $B$ and observations $y=B^\top\phi+f$, least squares gives $\hat\phi=(BB^\top)^+By$ in the mean-zero gauge. A single error changes every fitted rise in the original diamond. This need not happen on other graphs. On a tree every report fits exactly. The rotation example below has a zero vector sum and a nonidentity ordered product.
- **Derivation**:
  With a spanning tree, the fundamental cycle matrix $C_{\mathrm{fund}}$ has kernel $\mathrm{im}\,B^\top$. Integrate along the tree. Each chord agrees exactly when its cycle sum vanishes. Thus $s=C_{\mathrm{fund}}y=C_{\mathrm{fund}}f$ removes the heights while retaining all faults with the same syndrome as candidates.

  Every nonconstant rational height assignment changes across a cut separating two levels. Conversely the indicator of a minimum cut has nonzero differences precisely across that cut. The minimum nonzero support in the kernel is therefore the edge connectivity $\lambda(G)$, computed here by Stoer–Wagner. Two faults of weight at most $t$ with the same syndrome differ on at most $2t$ edges. They must agree for $2t<\lambda(G)$. Equality can leave the [diamond tie](assets/README.md#which-line-would-you-remeasure). For one faulty rotation on $K_4$, removing its edge leaves a connected graph. Integrate the remaining transports along a spanning tree and check every retained chord by ordered multiplication. A second distinct repair would agree on a still-connected graph after deleting both candidate edges, forcing it to coincide with the first.
- **Exact Rational Witness**:
  ```python
  from fractions import Fraction

  # Cayley rational SO(3, Q) holonomy on C_4 with zero abelian sum (+i + j - i - j = 0):
  rx_pos = [[Fraction(1), Fraction(0), Fraction(0)], [Fraction(0), Fraction(0), Fraction(-1)], [Fraction(0), Fraction(1), Fraction(0)]]
  ry_pos = [[Fraction(0), Fraction(0), Fraction(1)], [Fraction(0), Fraction(1), Fraction(0)], [Fraction(-1), Fraction(0), Fraction(0)]]
  rx_neg = [[Fraction(1), Fraction(0), Fraction(0)], [Fraction(0), Fraction(0), Fraction(1)], [Fraction(0), Fraction(-1), Fraction(0)]]
  ry_neg = [[Fraction(0), Fraction(0), Fraction(-1)], [Fraction(0), Fraction(1), Fraction(0)], [Fraction(1), Fraction(0), Fraction(0)]]
  mm = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
  hol = mm(mm(mm(rx_pos, ry_pos), rx_neg), ry_neg)
  assert sum(hol[i][i] for i in range(3)) == 0 and hol != [[Fraction(i == j) for j in range(3)] for i in range(3)]
  ```
  *(Full module: [`demonstrators/nonabelian_gauge_holonomy_and_cographic_faults.py`](demonstrators/nonabelian_gauge_holonomy_and_cographic_faults.py).)*

---

## 5. Zero-Hallucination Complement-Polarized Horn Closure

Definite Horn implications keep every coordinatewise intersection of valid rows. This can add words that violate parity. In the [extended Hamming code used here](demonstrators/relational_schema_repair_and_polarized_horn.py), `0x4B & 0x33 = 0x03` combines two valid words into an invalid word of weight two. Changing the first word to `0x0F` gives the same intersection but breaks the premise. That word fails a parity check. The closure adds 28 words on `[7,4,3]` and 36 on `[8,4,4]`.

In the four-bit example, intersecting even words can isolate any single bit. It cannot give a triple because only one even word contains all three bits.
- **Derivation**:
  Embed $\{0, 1\}^n \hookrightarrow \{0, 1\}^{2n}$ by $\iota(x) = (x, \mathbf{1}_n \oplus x)$. Every image $\iota(x)$ has Hamming weight $n$. Distinct $x \ne y$ differ at some bit $i$, where one carries `(1, 0)` and the other `(0, 1)`; their bitwise `AND` $\iota(x) \mathbin{\&} \iota(y)$ has `(0, 0)` at pair $i$ and weight strictly less than $n$. For $n>0$ even the empty intersection lies outside the image, with weight $2n$. At width zero that intersection produces the empty word even from empty input. For positive widths, $\mathrm{Cl}_{\wedge}(\iota(S)) \cap \iota(\{0,1\}^n) = \iota(S)$ for **every** $S \subseteq \{0,1\}^n$ (`0` invalid tuples).
- **Exact Witness**:
  ```python
  S = {x for x in range(16) if bin(x).count("1") % 2 == 0}
  def closure(rows, width):
      # Begin with the empty intersection. Each row may be kept or omitted.
      result = {(1 << width) - 1}
      for row in rows:
          result |= {a & row for a in result}
      return result

  assert closure(S, 4) - S == {1, 2, 4, 8}

  lift = lambda x: (x << 4) | (x ^ 0xF)
  pol_closure = closure(map(lift, S), 8)
  assert {x for x in range(16) if lift(x) in pol_closure} == S
  ```
  *(Full module: [`demonstrators/relational_schema_repair_and_polarized_horn.py`](demonstrators/relational_schema_repair_and_polarized_horn.py).)*

---

## 6. Odd-Prime Orbit Character Law, Zero-Mass Affine Run Couple & SI Case-Space Square

- **Derivations**:
  1. **Odd-Prime Orbit Character Law**: Let $p$ be an odd prime, $\gcd(b, p) = 1$, $L = \mathrm{ord}_p(b)$, and $H = (p - 1)/L$. By Euler's criterion, when $H$ is even $\chi_p(b) \equiv b^{(p-1)/2} = (b^L)^{H/2} \equiv 1 \pmod p$; when $H$ is odd, $L$ is necessarily even so $b^{L/2} \equiv -1 \pmod p$ and $b^{(p-1)/2} = (b^{L/2})^H \equiv (-1)^H = -1 \pmod p$. Hence $\chi_p(b) = (-1)^H$ and $\chi_p(a b^j) = \chi_p(a)(-1)^{Hj}$ for all $a \in \mathbb{F}_p^\times$, $j \ge 0$.
  2. **Zero-Mass Affine Run Couple**: Across $\{0, 1\}^L$, $\sum_{v \in \{0,1\}^L} (2^L - 3^{\mathrm{wt}(v)}) = 4^L - (1 + 3)^L = 0$, while path offsets $C(v) = \sum_{i : v_i = 1} 2^i 3^{\mathrm{wt}(v_{>i})}$ sum to $\sum_{i=0}^{L-1} 2^i \cdot 2^i \cdot (1 + 3)^{L - 1 - i} = L \cdot 4^{L-1}$.
  3. **SI case and spacing.** In `ms` and `Ms` the prefixes milli and mega differ by a factor of $10^9$. In `m s` the space makes the metre and second separate factors. In `M s` it leaves a prefix without a unit. Folding ASCII case and dropping spaces maps all four spellings to `ms`, hiding even the invalid one. Retain the space and the case before interpreting the units. The same case bit distinguishes `S` (siemens) from `s` (second).
- **Exact Witness**:
  ```python
  for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
      chi = lambda x: 0 if x % p == 0 else (1 if pow(x, (p - 1) // 2, p) == 1 else -1)
      for b in range(2, 21):
          if b % p == 0:
              continue
          L = next(k for k in range(1, p) if pow(b, k, p) == 1)
          H = (p - 1) // L
          for a in range(1, p):
              for j in range(L + 1):
                  assert chi(a * pow(b, j, p)) == chi(a) * ((-1) ** (H * j))
  ```
  *(Full modules: [`spectral_deconvolution_and_secded_stream.py`](demonstrators/spectral_deconvolution_and_secded_stream.py), [`collatz_seam_carry_and_horizon_bit.py`](demonstrators/collatz_seam_carry_and_horizon_bit.py), [`unicode_math_homograph_sanitizer.py`](demonstrators/unicode_math_homograph_sanitizer.py).)*

---

## License

All derivations and code in this repository are released under **[Apache-2.0](LICENSE)** (with Section 3 patent grant); the self-contained verification snippets above are also dedicated under **CC0-1.0**.

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: **[Overview](README.md)** · **[Demonstrators](demonstrators/README.md)** · **[Master Index](ALPHABET_DOSSIER_INDEX.md)** · **[Bit-by-Bit Guide](BIT_BY_BIT_GUIDE.md)** · **[Continuum Pillars](CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md)**
<!-- COSMIC-NAV-BOTTOM -->
