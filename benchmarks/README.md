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
| `BM-03` | **128K rotary positions and eviction** | Modulo jump of 2047 and 0/8 synthetic hits after eviction | Window translation, softmax mass and `ResCarry` | 131,072 bounded local indices, signed lags of ±4096 and 8/8 synthetic hits |
| `BM-04` | **fMRI Casorati `SVD` & `FD` Motion QC** | Hard MP cutoff ($S < \lambda_+ \to 0$), square $M=N$ shrinkage & fixed `0.20 mm` `FD` | Rectangular BBP $\eta_{\mathrm{GD}}(y) = \theta c_U c_V$ + dual-plane `[8,4,4]` `FD` sieve | **`-26.5%` clean / `-29.71%` motion MSE (`100%` win)**; catches `0.19 mm` drift |
| `BM-05` | **Network Faults & Gauge Holonomy** | $L^2$ pseudoinverse (`(29/8, 51/8)` smearing; `0` abelian $C_4$ loop sum) | Stoer–Wagner cut-distance $d_{\min} = \lambda(G)$ + rational Cayley $\mathrm{SO}(3,\mathbb{Q})$ holonomy | **`100%` exact 1- & 2-fault recovery** (`(3, 7)` exact) + **`6/6` fault matrices** |
| `BM-06` | **Relational & Parity Rule Synthesis** | Single-polarity AND-Horn closure (`28` & `36` false parity hallucinations) | Complement-polarized lift $\iota(x) = (x, \mathbf{1}_n \oplus x)$ + $2\times 2$ Berkson minor | **`0` hallucinated tuples** on every binary relation; `16/16` Berkson $\Delta = \det H$ |
| `BM-07` | **Confluent Rational & Pole Inversion** | Divided differences / Newton polynomial (`397.21` pole error) & frozen contact step | Confluent Cauchy–Jacobi Hankel residual + coupled contact step + `{0,1}` $\Phi_n$ classifier | **`0` rational pole error** at coalesced nodes; `73/120` binary $\Phi_n$ classified |
| `BM-08` | **Stream Journaling & Jitter Control** | `2.0x` parity overhead, full-history replay & `syn4 == 0` (`15/15` codeword slips missed) | `1.000x` stateless 2-byte `EpochInverse` + Law-4 `aft ^ un` `retime` + $\mathrm{GF}(8)$ trace ALU | **`1.000x` byte ratio**, $O(1)$ 2-byte seek, **`15/15` codeword slips rescued** |
| `BM-09` | **Multi-Radix Parity & Sequence Fields** | Power-of-2 single-plane `[7,4,3]` lock & unguarded $b^N - 1$ composite claim | Odd-prime character law $\chi(ab^j)=\chi(a)(-1)^{Hj}$ + $K_N$ guard + $\mathcal{F}_{b,p}$ rotation | **`45,644` $\chi$-orbit checks**, `42 = 21 + 21` dual planes, exact $K_N$ boundary |
| `BM-10` | **Sensor Calibration & Model Arbitrage** | Single-model `10`-sensor budget & uncalibrated blind-tread ($b \mid m$) floor sums | `77 / 140 / 168` free-vs.-conserved arbitrage + closed-form $b' = b + mh$ base shear | **`9` sensors suffice under conservation** (`792/1,232` uniform, `0` hub bias) |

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
   - *Which positions can share an index?* For $p=kL+r$ with $0\le r<L$, reflect $r$ to $L-1-r$ in odd windows. Call the result $f$. Then $p=(-1)^k f+kL+(k\bmod2)(L-1)$. Subtraction cancels any common translation. For $L=2048$, the local indices at 2047 and 2048 agree but their signed lag is 1. At 0 and 4096 even the orientations agree. The lag is 4096, or −4096 in reverse. Omitting every position between them leaves these lags unchanged. Renumbering the survivors consecutively would alter them.
   - *What can a gap change?* For a fixed query, let the retained weights sum to $Z$ with weighted average $o$. A removed block has mass $B$ and weighted sum $S$. The full average differs from $o$ by $(S-Bo)/(Z+B)$. Thus deletion preserves this head exactly when $S=Bo$. With weights 1 and 2 on values 2 and 4, the average is $10/3$. A zero value of weight 3 changes it to $10/6$. Even preserving this average for one query leaves other queries untested. The separate synthetic recurrence $R_l\leftarrow\gamma R_l+\sum P_j V_j$ scored 8/8 on its own clauses.
   - *What if the omitted values average exactly $o$?* Compare the original mass 3 at average $10/3$ with twice that mass at the same average. Add unit weight at value 0 or 1 on the same scale. The difference between those returns is $1/4$ for the first history and $1/7$ for the second. In general the difference $1/(Z+1)$ recovers the old mass, and the return at zero times $Z+1$ recovers the old numerator. The [Exact Residuals proof](https://github.com/TheCosmicPattern/exact-residuals/blob/main/lean/PRCTOne/UnboundedTessellation.lean) treats rational weights. These are controlled additions to a fixed head. Real prompts can change the query itself.

   - *Which direction matters across a gap?* Take the four equally weighted keys $(\pm2,\pm1)$ with all sign combinations and value equal to the second coordinate. The largest key variance lies along the first axis. Keeping only that direction erases the entire response $\tanh(q_2)$, even though the mean is right. Two slots at $(0,\pm1)$ with respective values $\pm1$ and mass two preserve that response inside the block. With other blocks present the missing factor $\cosh(2q_1)$ in its mass can matter.
   - *How many slots preserve the local response?* Absorb the reference query into positive weights. An increment $h$ multiplies each weight by $\exp(h^T k)$. Differentiating the weighted average at zero gives $C=E[(v-\bar v)(k-\bar k)^T]$. Preserving mass, both means and $C$ preserves the value and first derivative through any unchanged surrounding memory by the quotient rule. A projection onto a unit key direction $u$ retains only $Cuu^T$.
   - **Sharp bound with unrestricted synthetic keys and values.** With $n$ positive slots the centered keys span at most $n-1$ dimensions. Write $C=\sum_{i=1}^r a_i b_i^T$ with $r$ its rank. Use $n=r+1$ equal shares of the mass. Add $b_i$ to the mean key and $n a_i-\sum_j a_j$ to the mean value. For the last slot use offsets $-\sum_j b_j$ and $-\sum_j a_j$. Both offsets average to zero and the common value offset cancels in the cross moment. The [exact reference](../demonstrators/rope_way_extrapolation_and_barycentric_kv.py) uses rational elimination. [Tests](../tests/test_public_api_and_packaging.py) include the loss of curvature when a new slot joins. This bound concerns first derivatives with fixed membership. Mask changes, finite query moves and model accuracy require separate evidence.
   - *Which quantity was added exactly?* Integer sums of fixed rounded weights survive repartition when the accumulator covers every shift and total. At logits $0,2^{-32}$ and values $-1,1$, rounding each exponential to 30 fractional bits ties the weights. The real average is $\tanh(2^{-33})>0$. Under a common shift of $-200$, a fixed unit $2^{-256}$ cannot even encode the proposed 30-bit significands. Reproducible addition alone settles neither error.

   - **The same word twice.** Form the moment matrix $[1,V]^T\operatorname{diag}(w)[1,K]$ with occurrences as rows. Subtracting the means leaves a mass entry and the mass times $C$, so its rank is exactly the minimum above. If the augmented keys have independent rows and eight occurrences have seven independent augmented value rows with one repeat, the minimum is seven. Combine the repeat at its weighted mean key. This preserves the first derivative, yet the second derivative of its mass along a direction loses the total weight times the variance of the key projections.
   - **Across every query with arbitrary surrounding entries**, the exact minimum is the number of distinct keys, even for equal values. At each query the two unit additions above recover the mass. Restrict its sum of exponentials to a line separating every distinct key of the original and proposed blocks (avoid finitely many hyperplanes). Exponentials with distinct real rates are independent by dividing by the fastest and taking successive limits. Hence each key must retain its total weight. Combining identical keys with weighted mean values attains the bound. This assumes fixed keys, positive base weights and unrestricted real query increments. A model's reachable queries may admit further reductions.

   - **Could we keep seven of the original eight entries?** Let the rows of $A$ be $(1,k_i)$ and let $w_i>0$ be their weights at the reference query. Preserving the mass and the weighted key sum requires $A^T w'=A^T w$, with a zero weight at any omitted entry. When the rows are independent, the unique solution is $w'=w$. Every original entry is then necessary, even with arbitrary reweighting. In the eight-key example above, seven synthetic slots work because the replacement key can sit between the two occurrences. An eviction rule restricted to existing keys has no such choice.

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
   - *Split-exact formulation*: Packing `(info4(y), syn4(y))` into 1 byte (`1.000x` size) with stateless predecessor-pin `EpochInverse` enables $O(1)$ random access from any 2 adjacent bytes `(Y_{t-1}, Y_t)` with `0` checkpoints, while `retime = aft ^ un` detects all `15/15` nonzero codeword slips.

9. **`BM-09`: Multi-Radix Odd-Prime Orbit Character Law & Composite $K_N$ Boundary**
   - *Baseline defect*: Evaluating cyclic `[7,4,3]` codes only in dyadic bases $b = 2^k$ hides the reciprocal plane $B = \{3, 5, 6\}$ (`0b1101`), while claiming $W_N(r) + W_N((-r)\bmod m) = b^N - 1$ for all $r \ne 0$ fails on non-coprime/composite moduli whenever $m \mid b^N r$ (terminating radix-$b$ fractions of length $\le N$).
   - *Split-exact formulation*: For every odd prime $p$ and coprime base $b$ of multiplicative order $L$ (`H = (p-1)/L`), the Legendre character along every $b$-orbit satisfies $\chi_p(a b^j) = \chi_p(a)(-1)^{Hj}$ (`45,644` verified tuples), partitioning `[7,4,3]` into co-equal `Plane A` and `Plane B` (`42 = 21 + 21`), while $W_N(r) + W_N((-r)\bmod m) = (b^N - 1)[r \ne 0] + [r \in K_N \wedge r \ne 0]$ ($K_N = \{r : m \mid b^N r\}$) holds across all moduli $m \ge 2$.

10. **`BM-10`: `7`-Port `77 / 140 / 168` Conservation Arbitrage & Blind-Tread Shear**
    - *Baseline defect*: Designing parity sensors on a `7`-port monitor without accounting for global conservation $\sum_{s=0}^6 c_s = 0$ requires `10` parity readings (`14 - 4` instead of `14 - 5 = 9`) or concentrates load on a single hub port, while floor-quotient treads $\lfloor bx / m\rfloor$ collapse to constants whenever $b \mid m$.
    - *Split-exact formulation*: Restricting from $\mathbb{F}_2^7$ (`dim 7`) to the balanced hyperplane $\sum c_s = 0$ (`dim 6`) preserves `77` 4-footprints, eliminates `140 = 28 + 112` odd-weight footprints, creates `168` minimal 6-footprints, and admits `1,232` sufficient 9-reading sensor families where every one of the `14` readings appears in `792 / 1,232` families (`0` hub-port bias); base shear $b' = b + mh$ restores full tread multiplicity without matrix inversion.

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Bit-by-Bit Guide](../BIT_BY_BIT_GUIDE.md)** · **[Continuum Pillars](../CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md)**
<!-- COSMIC-NAV-BOTTOM -->
