# Ten-Domain Reference Benchmark Suite (`benchmarks/`)

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Bit-by-Bit Guide](../BIT_BY_BIT_GUIDE.md)** · **[Methods](../METHODS.md)**
<!-- COSMIC-NAV-TOP -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/benchmark_dominance_and_phase.svg">
  <source media="(prefers-color-scheme: light)" srcset="../assets/benchmark_dominance_and_phase_light.svg">
  <img alt="Reference Benchmark Visuals: Lossless BF16 Packing, Real-Time FD Motion Sieving, and Cographic Fault Repair" src="../assets/benchmark_dominance_and_phase_light.svg" width="100%">
</picture>

Deterministic, zero-dependency synthetic and exact-arithmetic microbenchmarks comparing projection-only, hard-thresholded, or single-chart baselines against split-exact residual-inverting methods (`Python 3.9+` standard library, [Apache-2.0](../LICENSE)). Every benchmark is defined from first principles below alongside [`run_benchmarks.py`](run_benchmarks.py).

> **Scope Note**: `BM-01` (`8,192` multi-octave BF16 weights), `BM-02` (sparse SwiGLU routing), `BM-03` (`128K` RoPE/KV eviction), and `BM-04` (`512 x 48` spiked Gaussian Casorati patches and 60-frame `FD` traces) use deterministic synthetic test benches designed to isolate each analytical mechanism reproducibly with zero external data downloads, not raw clinical DICOM archives or trained LLM checkpoints.

## Run the Benchmark Suite

```bash
python3 -B -W error benchmarks/run_benchmarks.py
python3 -B -W error benchmarks/run_benchmarks.py --markdown
python3 -B -W error benchmarks/run_benchmarks.py --json
```

---

## 1. Summary Table (`BM-01` .. `BM-10`)

| ID | Problem Domain | Standard Projection-Only Baseline | Split-Exact Residual Method | Verified Head-to-Head Result |
| :--- | :--- | :--- | :--- | :--- |
| `BM-01` | **BF16 Neural Weight Compression** | `zlib -9` (`12.80` bpw), `lzma` (`11.98` bpw), 4-bit sentinel (`303.63x` sign-flip outlier) | Headerless Fano-Octave `[8,4,4]` (`11.36` bpw) & `.rxp13` (`13.125` bpw $O(1)$ row access) | **`-0.63` bpw below `lzma`**, `0` bit errors, `0` entropy tables |
| `BM-02` | **Multiply-Free `GEMV` & Sparse SwiGLU** | `FP32` MAC (`2.0` permutation drift; `100%` `2^-41` tail cancellation) & zero-fill top-$k$ | Bitplane `popcount(X & Y) << (i+j)` + carry-save tail remainder + 4-bit SwiGLU sketch | **`0.0` drift across `24` orders**; **`5.13x` lower L2 error** at `87.5%` channel skip |
| `BM-03` | **128K `RoPE` Folding & `KV` Eviction** | Modulo-$L_0$ sawtooth phase jump (`2047`) & uncompensated `KV` drop (`0/8` recall) | `WAY`-bit conjugate reflection `RoPE` + discarded softmax LSE $Q_{h,s}$ + `ResCarry` | **`0` OOD angles** across `131,072` positions; **`8/8` `ResCarry` recall** & `0` prism drift |
| `BM-04` | **fMRI Casorati `SVD` & `FD` Motion QC** | Hard MP cutoff ($S < \lambda_+ \to 0$), square $M=N$ shrinkage & fixed `0.20 mm` `FD` | Rectangular BBP $\eta_{\mathrm{GD}}(y) = \theta c_U c_V$ + dual-plane `[8,4,4]` `FD` sieve | **`-26.5%` clean / `-29.71%` motion MSE (`100%` win)**; catches `0.19 mm` drift |
| `BM-05` | **Network Faults & Gauge Holonomy** | $L^2$ pseudoinverse (`(29/8, 51/8)` smearing; `0` abelian $C_4$ loop sum) | Stoer–Wagner cut-distance $d_{\min} = \lambda(G)$ + rational Cayley $\mathrm{SO}(3,\mathbb{Q})$ holonomy | **`100%` exact 1- & 2-fault recovery** (`(3, 7)` exact) + **`6/6` fault matrices** |
| `BM-06` | **Relational & Parity Rule Synthesis** | Single-polarity AND-Horn closure (`28` & `36` false parity hallucinations) | Complement-polarized lift $\iota(x) = (x, \mathbf{1}_n \oplus x)$ + $2\times 2$ Berkson minor | **`0` hallucinated tuples** on every binary relation; `16/16` Berkson $\Delta = \det H$ |
| `BM-07` | **Confluent Rational & Pole Inversion** | Divided differences / Newton polynomial (`397.21` pole error) & frozen contact step | Confluent Cauchy–Jacobi Hankel residual + coupled contact step + `{0,1}` $\Phi_n$ classifier | **`0` rational pole error** at coalesced nodes; `73/120` binary $\Phi_n$ classified |
| `BM-08` | **Stream Journaling & Jitter Control** | `2.0x` parity overhead, full-history replay & `syn4 == 0` (`15/15` codeword slips missed) | `1.000x` stateless 2-byte `EpochInverse` + Law-4 `aft ^ un` `retime` + $\mathrm{GF}(8)$ trace ALU | **`1.000x` byte ratio**, $O(1)$ 2-byte seek, **`15/15` codeword slips rescued** |
| `BM-09` | **Multi-Radix Parity & Sequence Fields** | Power-of-2 single-plane `[7,4,3]` lock & unguarded $b^N - 1$ composite claim | Odd-prime character law $\chi(ab^j)=\chi(a)(-1)^{Hj}$ + $K_N$ guard + $\mathcal{F}_{b,p}$ rotation | **`45,644` $\chi$-orbit checks**, `42 = 21 + 21` dual planes, exact $K_N$ boundary |
| `BM-10` | **Sensor Calibration & Model Arbitrage** | Single-model `10`-sensor budget & uncalibrated blind-tread ($1<b<m$, $b\mid m$) floor sums | `77 / 140 / 168` free-vs.-conserved arbitrage + closed-form $b' = b + mh$ base shear | **`9` sensors suffice under conservation** (`792/1,232` per reading); two count vectors recovered at bases 2 and 6 |

---

## 2. Self-Contained Mathematical Definitions (`BM-01` .. `BM-10`)

1. **`BM-01`: Lossless `bfloat16` Neural Weight Packing**
   - *Baseline defect*: IEEE-754 `bfloat16` packs `[sign_1 | exp_8 | mant_7]`. Standard byte-oriented LZ/Huffman coders (`zlib`, `bz2`, `lzma`) split the 8-bit exponent across byte boundaries (`bit 7` of the low byte and `bits 0..6` of the high byte), breaking exponent locality, while 4-bit `0xF` escape sentinels collide with valid mantissa nibbles (`0x3157 -> 0xB57F`, a `303.63x` sign-inverting corruption).
   - *Split-exact formulation*: Per row $r$, anchor `base_r = max(0, max_exp(r) - 31)` and modal 7-octave window `[m_r .. m_r + 6]`. Encode weights inside the 7-octave window as 3-bit Fano indices `0..6` (`> 95%` of synthetic multi-octave weights), emit `0b111` + 5-bit offset for outliers, and XOR-hinge the 7-bit mantissa against the sign bit `(sign << 7) | (mant ^ (0x7F if sign else 0))`. Result: `11.3574` bits/weight with `0` header tables, `0` entropy coder, and `0` bit errors (`-0.63` bpw below `lzma`; uniform random BF16 expands slightly above `16` bpw).

2. **`BM-02`: Associative Bitplane Contraction, 40-Bit Tail Remainder & Sketch-Filled SwiGLU**
   - *Baseline defect*: On $w = (+2^{20}, +1, +1, -2^{20})$ and $x = (+16, +1, +1, +16)$, `FP32` multiply-accumulate rounds $+2^{24} + 1 \to +2^{24}$ (`ulp = 2.0`), losing the true sum `2.0` (`100%` error) and drifting across `{0.0, 1.0, 2.0}` under the $4! = 24$ column permutations. Similarly, shared 40-bit block quantization on $x = (1, 1, 2^{-41})$ rounds $x_2 \to 0$, and sparse top-$k$ SwiGLU zero-filling omits $-\sum_{j \notin S} W_{\mathrm{down}}[:, j] a_j$.
   - *Split-exact formulation*: Expand integer significands into bitplanes $\sum_{i,j} (\mathrm{popcount}(P_i(W) \mathbin{\&} P_j(X)) \ll (i + j))$ (`0` multiplies, `0.0` permutation drift), retain sub-block remainder $r_i = x_i - q_i 2^{E_{\max}-39}$ in a second carry-save window, and populate skipped SwiGLU channels with the already-computed 4-bit `(sign, oct3)` routing sketch (`5.13x` lower $L^2$ error than an omniscient zero-fill oracle at `87.5%` channel skip).

3. **`BM-03`: `128K` `WAY`-Bit Folded `RoPE` & `ResCarry` `KV` Eviction**
   - *Baseline defect*: Wrapping token position $p \mapsto p \bmod L_0$ jumps by $L_0 - 1 = 2047$ at $p = k L_0$, while PI/NTK frequency scaling distorts local dot products and hard `KV` eviction drops diffuse early context (`0/8` multi-clause hits).
   - *Split-exact formulation*: Decompose $p = k L_0 + r$ (`divmod(p, L_0)`), set $w = k \mathbin{\&} 1$, $p_f = r$ if $w = 0$ else $L_0 - 1 - r$, and $\sigma_w = (-1)^w$. Because $R(-\phi) = C R(\phi) C$ where $C = \mathrm{diag}(1, -1)$, adjacent octave walls satisfy $p_f(k L_0 - 1) = p_f(k L_0)$ (`0` jump, `0` OOD angles across `131,072` tokens) with cross-wall chirality cocycle $\chi(k_1, k_2) = (k_1 \oplus k_2) \mathbin{\&} 1$ (distinguishing positions across octaves requires retaining the octave index $k$); evicted `(P_j, V_j)` slots accumulate into $R_l \leftarrow \gamma R_l + \sum P_j V_j$ (`8/8` multi-clause hits).

4. **`BM-04`: Rectangular Casorati `SVD` Shrinkage (`NORDIC`) & Dual-Plane `FD` Motion QC (`FIRMM`)**
   - *Baseline defect*: On an $M \times N$ patch matrix $Y = X + Z$ ($M \ne N$, Marchenko-Pastur edges $\lambda_\pm = \sigma(\sqrt{M} \pm \sqrt{N})$), hard truncation $S(S < \lambda_+) = 0$ leaves surviving singular values inflated by noise ($y > \theta$) and jumps discontinuously at $\lambda_+$, while square-matrix shrinkage sets $\lambda_- = 0$ and over-estimates weights by $+\lambda_-^2(y^2 - \lambda_+^2)/y^2 > 0$. On temporal framewise displacement (`FD`), fixed `< 0.20 mm` cutoffs score continuous `0.19 mm/frame` drift as `60/60` "good".
   - *Split-exact formulation*: Quadratic inversion of $y(\theta)^2 = \theta^{-2}(\theta^2 + \sigma^2 M)(\theta^2 + \sigma^2 N)$ gives $\theta_{\mathrm{spike}}(y)^2 = \frac{1}{2}\bigl(y^2 - \frac{\lambda_+^2+\lambda_-^2}{2} + \sqrt{D(y)}\bigr)$ with $D(y) = (y^2-\lambda_+^2)(y^2-\lambda_-^2)$. Multiplying by the noisy singular-vector cosine overlaps $c_U^2 = \frac{\theta^4 - \sigma^4 M N}{\theta^2(\theta^2 + \sigma^2 N)}$ and $c_V^2 = \frac{\theta^4 - \sigma^4 M N}{\theta^2(\theta^2 + \sigma^2 M)}$ cancels $\sqrt{D(y)}$ via $\theta^4 - \sigma^4 M N = \theta^2\sqrt{D(y)}$, giving $\eta_{\mathrm{GD}}(y) = \theta_{\mathrm{spike}}(y) c_U c_V = \frac{\sqrt{D(y)}}{y}$ (`-26.5%` VASO MSE, `-29.71%` motion MSE, `100%` win rate on synthetic Gaussian patches), paired with `(octave_3, mantissa_4)` + dual-plane `[8,4,4]` `FD` closure (`0/60` calm on `0.19 mm` drift vs. `54/60` calm on stillness + 1 spike).

5. **`BM-05`: Sparse Cographic Fault Localization & Non-Abelian Gauge Holonomy**
   - *Baseline defect*: Given edge measurements $y = B^\top\phi + f$ with sparse fault vector $f$, Moore-Penrose $L^2$ projection $\hat{\phi}_{L^2} = L^+ B y$ smears a single chord fault across all healthy edges (`(29/8, 51/8)` instead of exact `(3, 7)` on the Diamond graph), while abelian edge sums $\sum \pm u_e = 0$ vanish on non-commuting 3D rotation loops $R_x(90^\circ) R_y(90^\circ) R_x(-90^\circ) R_y(-90^\circ) \ne I_3$.
   - *Split-exact formulation*: Fundamental cycle matrix $C_{\mathrm{fund}}$ annihilates $B^\top\phi$ ($C_{\mathrm{fund}} y = C_{\mathrm{fund}} f$) and has minimum distance $d_{\min}(\ker_{\mathbb{Q}} C_{\mathrm{fund}}) = \lambda(G)$ (global min-cut), uniquely localizing up to $\lfloor(\lambda(G)-1)/2\rfloor$ edge faults with `0` smearing; non-abelian $\mathrm{SO}(3,\mathbb{Q})$ single-edge faults on $K_4$ ($\lambda = 3$) are inverted over $\mathbb{Q}$ via alternate spanning trees (`6/6` edges).

6. **`BM-06`: Complement-Polarized Zero-Hallucination Horn Closure**
   - *Baseline defect*: Positive intersection-closed (`AND`-Horn) hull synthesis on a binary relation $S \subseteq \{0,1\}^n$ closes under coordinatewise bitwise `AND`, fabricating `28` false words on `[7,4,3]` and `36` false words on `[8,4,4]` (`0x0F & 0x33 = 0x03`, weight `2`, invalid).
   - *Split-exact formulation*: Lifting each row via $\iota(x) = (x, \mathbf{1}_n \oplus x) \in \{0,1\}^{2n}$ maps distinct binary vectors to incomparable constant-weight-$n$ vectors: any coordinatewise `AND` of $\ge 2$ distinct lifted vectors has weight $< n$ and misses $\iota(\{0,1\}^n)$ identically, yielding `0` hallucinated tuples on every subset $S \subseteq \{0,1\}^n$.

7. **`BM-07`: Confluent Cauchy-Jacobi Pole Inversion & `{0,1}` Cyclotomic Classifier**
   - *Baseline defect*: Divided differences $(f(x_1) - f(x_0))/(x_1 - x_0)$ divide by zero when sample nodes coalesce ($x_1 \to x_0$), and polynomial Newton interpolation diverges near rational poles (`397.21` error at $x = 2.999$ near pole $x = 3$).
   - *Split-exact formulation*: Confluent Hankel / Cauchy-Jacobi linear relations on jet Taylor coefficients recover exact denominator polynomials $Q(x)$ over $\mathbb{Q}$ at coalesced nodes (`0` error), while normalized cyclotomic divided difference $Q_n(X) = (\Phi_n(X) - \Phi_n(1))/(X - 1)$ has coefficients in $\{0, 1\}$ if and only if $n = 1$, $n = 2^a$, or $\omega(n) = 2$ (`73 / 120` for $1 \le n \le 120$).

8. **`BM-08`: `1.000x` Stateless `EpochInverse` Stream & Clockless Jitter Control**
   - *Baseline defect*: Appending `[8,4,4]` parity nibbles bloats byte streams to `2.0x`, stateful prefix journals require full-stream replay from byte `0`, and checking `syn4(W_t ^ P_{t-1}) == 0` alone misses all `15` nonzero `[8,4,4]` codeword arrival slips (`aft == 0` while `un != 0`).
   - *What runs:* The full benchmark stores one relative byte $Y_t$ per input byte. Recover the input by XOR with the previous relative byte, using zero at the first position or when the preceding syndrome vanishes. A separate example packs the information and syndrome fields and decodes a page from its saved state. Both benchmark modes exercise the timing calculation. For all 15 nonzero codewords, the syndrome alone misses the shifted arrivals, while the complete calculation returns each lane's actual arrival plus its period. Only the full run reports the journal result.

9. **`BM-09`: Multi-Radix Odd-Prime Orbit Character Law & Composite $K_N$ Boundary**
   - *Baseline defect*: Evaluating cyclic `[7,4,3]` codes only in dyadic bases $b = 2^k$ hides the reciprocal plane $B = \{3, 5, 6\}$ (`0b1101`), while claiming $W_N(r) + W_N((-r)\bmod m) = b^N - 1$ for all $r \ne 0$ fails on non-coprime/composite moduli whenever $m \mid b^N r$ (terminating radix-$b$ fractions of length $\le N$).
   - *Split-exact formulation*: For every odd prime $p$ and coprime base $b$ of multiplicative order $L$ (`H = (p-1)/L`), the Legendre character along every $b$-orbit satisfies $\chi_p(a b^j) = \chi_p(a)(-1)^{Hj}$ (`45,644` verified tuples), partitioning `[7,4,3]` into co-equal `Plane A` and `Plane B` (`42 = 21 + 21`), while $W_N(r) + W_N((-r)\bmod m) = (b^N - 1)[r \ne 0] + [r \in K_N \wedge r \ne 0]$ ($K_N = \{r : m \mid b^N r\}$) holds across all moduli $m \ge 2$.

10. **`BM-10`: `7`-Port `77 / 140 / 168` Conservation Arbitrage & Blind-Tread Shear**
    - *Seven-port sensor.* Without the conservation condition, ten parity readings are needed ($14-4$). Restricting $\mathbb{F}_2^7$ to the six-dimensional hyperplane $\sum c_s=0$ reduces that minimum to nine ($14-5$). It preserves 77 four-place footprints, excludes $140=28+112$ odd-weight footprints and introduces 168 minimal six-place footprints. Each of the fourteen readings occurs in 792 of the 1,232 sufficient nine-reading families.
    - *Translated quotient sums.* For a proper divisor $1<b<m$, the row $\lfloor bx/m\rfloor$ has constant blocks of $m/b$ consecutive residues. At $m=4$, bases 0 and 1 read zero throughout, base 2 reads $(0,0,1,1)$, and base 4 reads $(0,1,2,3)$. The populations $(1,0,2,0)$ and $(0,1,1,1)$ give identical base-2 sums $(2,2,1,1)$ across all four shifts. At base 6 their sums are $(6,9,3,6)$ and $(8,7,5,4)$. The benchmark recovers each population from its aligned measurements and checks it against both sets of sums. More generally the second base is $b'=b+mh$ with nonzero integer $h$, and the reconstruction uses no matrix inversion.

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Bit-by-Bit Guide](../BIT_BY_BIT_GUIDE.md)** · **[Continuum Pillars](../CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md)**
<!-- COSMIC-NAV-BOTTOM -->
