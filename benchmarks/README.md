# Ten-Domain Reference Benchmark Suite (`benchmarks/`)

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Bit-by-Bit Guide](../BIT_BY_BIT_GUIDE.md)** · **[Methods](../METHODS.md)**
<!-- COSMIC-NAV-TOP -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/benchmark_dominance_and_phase.svg">
  <source media="(prefers-color-scheme: light)" srcset="../assets/benchmark_dominance_and_phase_light.svg">
  <img alt="Compression, motion and two surveys. An exact rise of 7 from site 1 to 3 settles only the original survey." src="../assets/benchmark_dominance_and_phase_light.svg" width="100%">
</picture>

[Read the plotted values and all the survey repairs](../assets/README.md#which-line-would-you-remeasure) · [Choose a direction before seeing the readings](#which-way-should-the-surveyor-go)

Deterministic, zero-dependency synthetic and exact-arithmetic microbenchmarks comparing projection-only, hard-thresholded, or single-chart baselines against split-exact residual-inverting methods (`Python 3.9+` standard library, [Apache-2.0](../LICENSE)). Every benchmark is defined from first principles below alongside [`run_benchmarks.py`](run_benchmarks.py).

> **Scope.** BM-01 through BM-04 use deterministic synthetic data. BM-04 runs the SVD on rank-three 36 × 12 patches and checks the edge ratio separately for 512 × 48. Motion traces span 60 frames. These experiments establish no clinical or trained-model performance.

## Run the Benchmark Suite

```bash
python3 -B -W error benchmarks/run_benchmarks.py
python3 -B -W error benchmarks/run_benchmarks.py --markdown
python3 -B -W error benchmarks/run_benchmarks.py --json
```

For each run, `ns` records the interval ending at each result. The intervals add to `total_elapsed_ns`. The millisecond fields are decimal strings carrying the same ticks. The clock resolution can be coarser than its unit.

---

## 1. Summary Table (`BM-01` .. `BM-10`)

| ID | Problem Domain | Standard Projection-Only Baseline | Split-Exact Residual Method | Verified Head-to-Head Result |
| :--- | :--- | :--- | :--- | :--- |
| `BM-01` | **BF16 Neural Weight Compression** | `zlib -9` (`12.80` bpw), `lzma` (`11.98` bpw), 4-bit sentinel (`303.63x` sign-flip outlier) | Headerless Fano-Octave `[8,4,4]` (`11.36` bpw) & `.rxp13` (`13.125` bpw $O(1)$ row access) | **`-0.63` bpw below `lzma`**, `0` bit errors, `0` entropy tables |
| `BM-02` | **Multiply-Free `GEMV` & Sparse SwiGLU** | `FP32` MAC (`2.0` permutation drift; `100%` `2^-41` tail cancellation) & zero-fill top-$k$ | Bitplane `popcount(X & Y) << (i+j)` + carry-save tail remainder + 4-bit SwiGLU sketch | **`0.0` drift across `24` orders**; **`5.13x` lower L2 error** at `87.5%` channel skip |
| `BM-03` | **128K rotary positions and eviction** | Modulo jump of 2047 and 0/8 synthetic hits after eviction | Window translation, softmax mass and `ResCarry` | 131,072 bounded local indices, signed lags of ±4096 and 8/8 synthetic hits |
| `BM-04` | **Signal recovery in synthetic image patches** | Hard threshold, square-aspect shrinkage, fixed framewise displacement cutoff | Rectangular shrinkage and two motion readings | Against the hard threshold, both squared error and signal gain fell in 24/24 clean and 24/24 contaminated patches. All 60 drifting frames passed the fixed cutoff and none belonged to a calm epoch. |
| `BM-05` | **Network faults and rotations** | Least squares changes all five diamond rises. A vector sum misses the order of rotations. | Cut distance and rational rotation products | Two diamond repairs. The tested faults on the complete graphs were recovered. [Counting a shared rotation twice](../cosmic_pattern/README.md#can-a-rational-cost-require-irrational-rotations) can remove every rational minimizer. |
| `BM-06` | **Relational & Parity Rule Synthesis** | Single-polarity AND-Horn closure (`28` & `36` false parity hallucinations) | Complement-polarized lift $\iota(x) = (x, \mathbf{1}_n \oplus x)$ + $2\times 2$ Berkson minor | **`0` hallucinated tuples** on every positive-width binary relation; `16/16` Berkson $\Delta = \det H$ |
| `BM-07` | **Confluent Rational & Pole Inversion** | Divided differences / Newton polynomial (`397.21` pole error) & frozen contact step | Confluent Cauchy–Jacobi Hankel residual + coupled contact step + `{0,1}` $\Phi_n$ classifier | **`0` rational pole error** at coalesced nodes; `73/120` binary $\Phi_n$ classified |
| `BM-08` | **Stream Journaling & Jitter Control** | `2.0x` parity overhead, full-history replay & `syn4 == 0` (`15/15` codeword slips missed) | `1.000x` stateless 2-byte `EpochInverse` + paired arrival-phase / syndrome retiming + $\mathrm{GF}(8)$ trace ALU | **`1.000x` byte ratio**, $O(1)$ 2-byte seek, **`15/15` codeword slips rescued** |
| `BM-09` | **Multi-Radix Parity & Sequence Fields** | Power-of-2 single-plane `[7,4,3]` lock & unguarded $b^N - 1$ composite claim | Odd-prime character law $\chi(ab^j)=\chi(a)(-1)^{Hj}$ + $K_N$ guard + $\mathcal{F}_{b,p}$ rotation | **`45,644` $\chi$-orbit checks**, `42 = 21 + 21` dual planes, exact $K_N$ boundary |
| `BM-10` | **Sensor Calibration & Model Arbitrage** | Single-model `10`-sensor budget & uncalibrated blind-tread ($1<b<m$, $b\mid m$) floor sums | `77 / 140 / 168` free-vs.-conserved arbitrage + closed-form $b' = b + mh$ base shear | **`9` sensors suffice under conservation** (`792/1,232` per reading); two count vectors recovered at bases 2 and 6 |

---

## 2. Self-Contained Mathematical Definitions (`BM-01` .. `BM-10`)

1. **`BM-01`: Lossless `bfloat16` Neural Weight Packing**
   - *Baseline defect*: IEEE-754 `bfloat16` packs `[sign_1 | exp_8 | mant_7]`. Standard byte-oriented LZ/Huffman coders (`zlib`, `bz2`, `lzma`) split the 8-bit exponent across byte boundaries (`bit 7` of the low byte and `bits 0..6` of the high byte), breaking exponent locality, while 4-bit `0xF` escape sentinels collide with valid mantissa nibbles (`0x3157 -> 0xB57F`, a `303.63x` sign-inverting corruption).
   - *Split-exact formulation*: Per row $r$, anchor `base_r = max(0, max_exp(r) - 31)` and modal 7-octave window `[m_r .. m_r + 6]`. Encode weights inside the 7-octave window as 3-bit Fano indices `0..6` (`> 95%` of synthetic multi-octave weights), emit `0b111` + 5-bit offset for outliers, and XOR-hinge the 7-bit mantissa against the sign bit `(sign << 7) | (mant ^ (0x7F if sign else 0))`. Result: `11.3574` bits/weight with `0` header tables, `0` entropy coder, and `0` bit errors (`-0.63` bpw below `lzma`; uniform random BF16 expands slightly above `16` bpw).

2. **`BM-02`: Associative Bitplane Contraction, 40-Bit Tail Remainder & Sketch-Filled SwiGLU**
   - *Baseline defect*: On $w = (+2^{20}, +1, +1, -2^{20})$ and $x = (+16, +1, +1, +16)$, `FP32` multiply-accumulate rounds $+2^{24} + 1 \to +2^{24}$ (`ulp = 2.0`), losing the true sum `2.0` (`100%` error in that sequential order; across the $4! = 24$ labelled column permutations, `8` return `0.0` or `1.0` while `16` return `2.0`). Similarly, shared 40-bit block quantization on $x = (1, 1, 2^{-41})$ rounds $x_2 \to 0$ (see the wide-path contract in [kernels `exact_dot_f40.md`](https://github.com/TheCosmicPattern/kernels/blob/main/docs/exact_dot_f40.md)), and sparse top-$k$ SwiGLU zero-filling omits $-\sum_{j \notin S} W_{\mathrm{down}}[:, j] a_j$.
   - *Split-exact formulation*: Expand integer significands into bitplanes $\sum_{i,j} (\mathrm{popcount}(P_i(W) \mathbin{\&} P_j(X)) \ll (i + j))$ (`0` multiplies, `0.0` permutation drift), retain sub-block remainder $r_i = x_i - q_i 2^{E_{\max}-39}$ in a second carry-save window, and populate skipped SwiGLU channels with the already-computed 4-bit `(sign, oct3)` routing sketch (`5.13x` lower $L^2$ error than an omniscient zero-fill oracle at `87.5%` channel skip).

3. **`BM-03`: `128K` Folded Rotary Positions & `ResCarry` `KV` Eviction**
   - *Baseline defect*: Wrapping token position $p \mapsto p \bmod L_0$ jumps by $L_0 - 1 = 2047$ at $p = k L_0$, while PI/NTK frequency scaling distorts local dot products and hard `KV` eviction drops diffuse early context (`0/8` multi-clause hits).
   - *Which positions can share an index?* For $p=kL+r$ with $0\le r<L$, reflect $r$ to $L-1-r$ in odd windows. Call the result $f$. Then $p=(-1)^k f+kL+(k\bmod2)(L-1)$. Subtraction cancels any common translation. For $L=2048$, the local indices at 2047 and 2048 agree but their signed lag is 1. At 0 and 4096 even the orientations agree. The lag is 4096, or −4096 in reverse. Omitting every position between them leaves these lags unchanged. Renumbering the survivors consecutively would alter them.
   - *What can a gap change?* For a fixed query, let the retained weights sum to $Z$ with weighted average $o$. A removed block has mass $B$ and weighted sum $S$. The full average differs from $o$ by $(S-Bo)/(Z+B)$. Thus deletion preserves this head exactly when $S=Bo$. With weights 1 and 2 on values 2 and 4, the average is $10/3$. A zero value of weight 3 changes it to $10/6$. Even preserving this average for one query leaves other queries untested. The separate synthetic recurrence $R_l\leftarrow\gamma R_l+\sum P_j V_j$ scored 8/8 on its own clauses.
   - *What if the omitted values average exactly $o$?* Compare the original mass 3 at average $10/3$ with twice that mass at the same average. Add unit weight at value 0 or 1 on the same scale. The difference between those returns is $1/4$ for the first history and $1/7$ for the second. In general the difference $1/(Z+1)$ recovers the old mass, and the return at zero times $Z+1$ recovers the old numerator. The [Exact Residuals proof](https://github.com/TheCosmicPattern/exact-residuals/blob/main/lean/PRCTOne/UnboundedTessellation.lean) treats rational weights. These are controlled additions to a fixed head. Real prompts can change the query itself.

   - *Which direction matters across a gap?* Take the four equally weighted keys $(\pm2,\pm1)$ with all sign combinations and value equal to the second coordinate. The largest key variance lies along the first axis. Keeping only that direction erases the entire response $\tanh(q_2)$, even though the mean is right. Two slots at $(0,\pm1)$ with respective values $\pm1$ and mass two preserve that response inside the block. With other blocks present the missing factor $\cosh(2q_1)$ in its mass can matter. For example, multiply the positive and negative horizontal weights by $2$ and $1/2$, and do the same vertically. The full block has weighted sum $15/4$ and mass $25/4$. The two slots have sum $3$ and mass $5$. Both average to $3/5$. Include one unchanged zero-valued entry of unit weight: the averages become $15/29$ and $1/2$. An unchanged background entry makes the lost mass observable.
   - *How many slots preserve the local response?* Absorb the reference query into positive weights. An increment $h$ multiplies each weight by $\exp(h^T k)$. Differentiating the weighted average at zero gives $C=E[(v-\bar v)(k-\bar k)^T]$. Preserving mass, both means and $C$ preserves the value and first derivative through any unchanged surrounding memory by the quotient rule. A projection onto a unit key direction $u$ retains only $Cuu^T$.
   - **Sharp bound with unrestricted synthetic keys and values.** With $n$ positive slots the centered keys span at most $n-1$ dimensions. Write $C=\sum_{i=1}^r a_i b_i^T$ with $r$ its rank. Use $n=r+1$ equal shares of the mass. Add $b_i$ to the mean key and $n a_i-\sum_j a_j$ to the mean value. For the last slot use offsets $-\sum_j b_j$ and $-\sum_j a_j$. Both offsets average to zero and the common value offset cancels in the cross moment. The [exact reference](../demonstrators/rope_way_extrapolation_and_barycentric_kv.py) uses rational elimination. [Tests](../tests/test_public_api_and_packaging.py) include the loss of curvature when a new slot joins. This bound concerns first derivatives with fixed membership. Mask changes, finite query moves and model accuracy require separate evidence.
   - *Which quantity was added exactly?* Integer sums of fixed rounded weights survive repartition when the accumulator covers every shift and total. At logits $0,2^{-32}$ and values $-1,1$, rounding each exponential to 30 fractional bits ties the weights. The real average is $\tanh(2^{-33})>0$. Under a common shift of $-200$, a fixed unit $2^{-256}$ cannot even encode the proposed 30-bit significands. Reproducible addition alone settles neither error.

   - **The same word twice.** Form the moment matrix $[1,V]^T\mathrm{diag}(w)[1,K]$ with occurrences as rows. Subtracting the means leaves a mass entry and the mass times $C$, so its rank is exactly the minimum above. If the augmented keys have independent rows and eight occurrences have seven independent augmented value rows with one repeat, the minimum is seven. Combine the repeat at its weighted mean key. This preserves the first derivative, yet the second derivative of its mass along a direction loses the total weight times the variance of the key projections.
   - **Across every query with arbitrary surrounding entries**, the exact minimum is the number of distinct keys, even for equal values. At each query the two unit additions above recover the mass. Restrict its sum of exponentials to a line separating every distinct key of the original and proposed blocks (avoid finitely many hyperplanes). Exponentials with distinct real rates are independent by dividing by the fastest and taking successive limits. Hence each key must retain its total weight. Combining identical keys with weighted mean values attains the bound. This assumes fixed keys, positive base weights and unrestricted real query increments. A model's reachable queries may admit further reductions.

   - **Could we keep seven of the original eight entries?** Let the rows of $A$ be $(1,k_i)$ and let $w_i>0$ be their weights at the reference query. Preserving the mass and the weighted key sum requires $A^T w'=A^T w$, with a zero weight at any omitted entry. When the rows are independent, the unique solution is $w'=w$. Every original entry is then necessary, even with arbitrary reweighting. In the eight-key example above, seven synthetic slots work because the replacement key can sit between the two occurrences. An eviction rule restricted to existing keys has no such choice.

   - **When can that midpoint survive the next query?** Suppose two visible occurrences have the same value and positive weights $u,v$ at the reference query. Write $\bar k=(u k_1+v k_2)/(u+v)$. After a query displacement $h$, the replacement mass is $(u+v)\exp(h^T\bar k)$. Strict convexity of the exponential puts it below the original $u\exp(h^Tk_1)+v\exp(h^Tk_2)$ unless $h^T(k_1-k_2)=0$, in which case they are equal. Thus an entire plane of query changes can preserve the merge exactly. Away from it, a different surrounding value can expose the mass discrepancy even while the two occurrences still agree in value. This criterion assumes both remain visible.

4. **`BM-04`: Rectangular Casorati `SVD` Shrinkage (`NORDIC`) & Dual-Plane `FD` Motion QC (`FIRMM`)**
   - *Baseline defect*: On an $M \times N$ patch matrix $Y = X + Z$ ($M \ne N$, Marchenko-Pastur edges $\lambda_\pm = \sigma(\sqrt{M} \pm \sqrt{N})$), hard truncation $S(S < \lambda_+) = 0$ leaves surviving singular values inflated by noise ($y > \theta$) and jumps discontinuously at $\lambda_+$, while square-matrix shrinkage sets $\lambda_- = 0$ and over-estimates weights by $+\lambda_-^2(y^2 - \lambda_+^2)/y^2 > 0$. On temporal framewise displacement (`FD`), fixed `< 0.20 mm` cutoffs score continuous `0.19 mm/frame` drift as `60/60` "good".
   - *Split-exact formulation*: Quadratic inversion of $y(\theta)^2 = \theta^{-2}(\theta^2 + \sigma^2 M)(\theta^2 + \sigma^2 N)$ gives $\theta_{\mathrm{spike}}(y)^2 = \frac{1}{2}\bigl(y^2 - \frac{\lambda_+^2+\lambda_-^2}{2} + \sqrt{D(y)}\bigr)$ with $D(y) = (y^2-\lambda_+^2)(y^2-\lambda_-^2)$. Multiplying by the noisy singular-vector cosine overlaps $c_U^2 = \frac{\theta^4 - \sigma^4 M N}{\theta^2(\theta^2 + \sigma^2 N)}$ and $c_V^2 = \frac{\theta^4 - \sigma^4 M N}{\theta^2(\theta^2 + \sigma^2 M)}$ cancels $\sqrt{D(y)}$ via $\theta^4 - \sigma^4 M N = \theta^2\sqrt{D(y)}$, giving $\eta_{\mathrm{GD}}(y) = \theta_{\mathrm{spike}}(y) c_U c_V = \frac{\sqrt{D(y)}}{y}$.
   - Rectangular shrinkage reduced mean squared error by 26.5% on the clean synthetic ensemble and 29.71% on the contaminated ensemble relative to the hard threshold. In the separate 60-frame displacement example, none of the drifting frames met the calm-epoch criterion. With one spike, 57 frames did. The traces $(0,0.099,0)$ and $(0,0.100,0)$ mm yield identical bytes and epoch boundaries. All three frames in the first trace meet the calm criterion. The maximum in the second reaches the strict cutoff of 0.100 mm, so none do.
   - **What did the smaller error preserve?** On each of the 24 clean and 24 contaminated synthetic patches, rectangular shrinkage lowered both squared error and gain along the true signal compared with the hard threshold. On the clean patches, mean gain fell from 0.9862 to 0.7741. Gain divides the inner product of truth and estimate by the squared norm of truth. Reversing the regression divides by the squared norm of the estimate. Its mean absolute deviation from 1 improved from 0.2432 to 0.0403 on the same clean patches. Each slope requires a nonzero predictor. [Run the comparison](../demonstrators/spiked_casorati_svd_and_fd_epoch_sieve.py).
   - With rank-one amplitude $\theta$ and positive direction overlap $c$, the loss for amplitude $a$ is $(a-\theta c)^2+\theta^2(1-c^2)$. At the minimum the slopes are $1,c^2$. Forcing the second to one requires $a=\theta/c$ and costs an extra $\theta^2(1-c^2)^2/c^2$. The latter choice requires the true parameters or a justified estimator. For complex noise with independent components of standard deviation $s$, the entry RMS is $\sqrt2\,s$. See the [calculation](../demonstrators/spiked_casorati_svd_and_fd_epoch_sieve.py) and the separate [VASO study](https://doi.org/10.3389/fnins.2024.1499762). The synthetic comparison cannot establish a patient outcome.

5. **`BM-05`: Sparse Cographic Fault Localization & Non-Abelian Gauge Holonomy**
   - [Which way should the surveyor go?](#which-way-should-the-surveyor-go) With one unidentified instrument, reversing a line can settle a tie that every forward measurement leaves open.
   - The [two surveys](../assets/README.md#which-line-would-you-remeasure) agree on the rise from 1 to 2 even when every ungrounded height is in doubt. The diamond has edge connectivity two. One error can be detected and its location can still be ambiguous. In the separate rotation experiment, opposite rotations sum to zero as vectors while their ordered product $R_x(90^\circ)R_y(90^\circ)R_x(-90^\circ)R_y(-90^\circ)$ differs from the identity.
   - *Split-exact formulation*: Fundamental cycle matrix $C_{\mathrm{fund}}$ annihilates $B^\top\phi$ ($C_{\mathrm{fund}} y = C_{\mathrm{fund}} f$) and has minimum distance $d_{\min}(\ker_{\mathbb{Q}} C_{\mathrm{fund}}) = \lambda(G)$ (global min-cut), uniquely localizing up to $\lfloor(\lambda(G)-1)/2\rfloor$ edge faults with `0` smearing; non-abelian $\mathrm{SO}(3,\mathbb{Q})$ single-edge faults on $K_4$ ($\lambda = 3$) are inverted over $\mathbb{Q}$ via alternate spanning trees (`6/6` edges).

6. <a id="bm-06"></a>**`BM-06`: Complement-Polarized Zero-Hallucination Horn Closure** · [Try four bits](../ECOSYSTEM_OUTREACH_AND_PR_PLAYBOOK.md#5-zero-hallucination-complement-polarized-horn-closure)
   - Intersecting the rows of a binary relation can add false words. [Check both inputs](../ECOSYSTEM_OUTREACH_AND_PR_PLAYBOOK.md#5-zero-hallucination-complement-polarized-horn-closure) before using the output as a counterexample. The same two bits can survive even when an input is invalid.
   - *Split-exact formulation*: Lifting each row via $\iota(x) = (x, \mathbf{1}_n \oplus x) \in \{0,1\}^{2n}$ maps distinct binary vectors to incomparable constant-weight-$n$ vectors: any coordinatewise `AND` of $\ge 2$ distinct lifted vectors has weight $< n$ and misses $\iota(\{0,1\}^n)$ identically, yielding `0` hallucinated tuples on every subset $S \subseteq \{0,1\}^n$ with $n>0$. The empty meet has weight $2n$, so it too misses the lift. At width zero it is the unique empty word, even for empty input. The tester keeps this exception and tries all 276 relations of widths one through three. This argument starts with an explicit relation. The [Boolean circuit paper](https://github.com/TheCosmicPattern/p-vs-np) separately tracks what it costs to find satisfying rows.

7. **`BM-07`: Confluent Cauchy-Jacobi Pole Inversion & `{0,1}` Cyclotomic Classifier**
   - *Baseline defect*: Divided differences $(f(x_1) - f(x_0))/(x_1 - x_0)$ divide by zero when sample nodes coalesce ($x_1 \to x_0$), and polynomial Newton interpolation diverges near rational poles (`397.21` error at $x = 2.999$ near pole $x = 3$).
   - *Split-exact formulation*: Confluent Hankel / Cauchy-Jacobi linear relations on jet Taylor coefficients recover exact denominator polynomials $Q(x)$ over $\mathbb{Q}$ at coalesced nodes (`0` error), while normalized cyclotomic divided difference $Q_n(X) = (\Phi_n(X) - \Phi_n(1))/(X - 1)$ has coefficients in $\{0, 1\}$ if and only if $n = 1$, $n = 2^a$, or $\omega(n) = 2$ (`73 / 120` for $1 \le n \le 120$).

8. **`BM-08`: `1.000x` Stateless `EpochInverse` Stream & Clockless Jitter Control**
   - *Baseline defect*: Appending `[8,4,4]` parity nibbles bloats byte streams to `2.0x`, stateful prefix journals require full-stream replay from byte `0`, and checking `syn4(W_t ^ P_{t-1}) == 0` alone misses all `15` nonzero `[8,4,4]` codeword arrival slips (syndrome vanishes while arrival offset is nonzero).
   - *What runs:* The full benchmark stores one relative byte $Y_t$ per input byte. Recover the input by XOR with the previous relative byte, using zero at the first position or when the preceding syndrome vanishes. A separate example packs the information and syndrome fields and decodes a page from its saved state. Both benchmark modes exercise the timing calculation. For all 15 nonzero codewords, the syndrome alone misses the shifted arrivals, while the complete calculation returns each lane's actual arrival plus its period. Only the full run reports the journal result.

9. **`BM-09`: Multi-Radix Odd-Prime Orbit Character Law & Composite $K_N$ Boundary**
   - *Baseline defect*: Evaluating cyclic `[7,4,3]` codes only in dyadic bases $b = 2^k$ hides the reciprocal plane $B = \{3, 5, 6\}$ (`0b1101`), while claiming $W_N(r) + W_N((-r)\bmod m) = b^N - 1$ for all $r \ne 0$ fails on non-coprime/composite moduli whenever $m \mid b^N r$ (terminating radix-$b$ fractions of length $\le N$).
   - *Split-exact formulation*: For every odd prime $p$ and coprime base $b$ of multiplicative order $L$ (`H = (p-1)/L`), the Legendre character along every $b$-orbit satisfies $\chi_p(a b^j) = \chi_p(a)(-1)^{Hj}$ (`45,644` verified tuples), partitioning `[7,4,3]` into co-equal `Plane A` and `Plane B` (`42 = 21 + 21`), while $W_N(r) + W_N((-r)\bmod m) = (b^N - 1)[r \ne 0] + [r \in K_N \wedge r \ne 0]$ ($K_N = \{r : m \mid b^N r\}$) holds across all moduli $m \ge 2$.

10. **`BM-10`: `7`-Port `77 / 140 / 168` Conservation Arbitrage & Blind-Tread Shear**
    - *Seven-port sensor.* Without the conservation condition, ten parity readings are needed ($14-4$). Restricting $\mathbb{F}_2^7$ to the six-dimensional hyperplane $\sum c_s=0$ reduces that minimum to nine ($14-5$). It preserves 77 four-place footprints, excludes $140=28+112$ odd-weight footprints and introduces 168 minimal six-place footprints. Each of the fourteen readings occurs in 792 of the 1,232 sufficient nine-reading families.
    - *Translated quotient sums.* For a proper divisor $1<b<m$, the row $\lfloor bx/m\rfloor$ has constant blocks of $m/b$ consecutive residues. At $m=4$, bases 0 and 1 read zero throughout, base 2 reads $(0,0,1,1)$, and base 4 reads $(0,1,2,3)$. The populations $(1,0,2,0)$ and $(0,1,1,1)$ give identical base-2 sums $(2,2,1,1)$ across all four shifts. At base 6 their sums are $(6,9,3,6)$ and $(8,7,5,4)$. The benchmark recovers each population from its aligned measurements and checks it against both sets of sums. More generally the second base is $b'=b+mh$ with nonzero integer $h$, and the reconstruction uses no matrix inversion.

## Which way should the surveyor go?

In the [two surveys](../assets/README.md#which-line-would-you-remeasure), site 3 is either 10 or 15 above site 0. You can send someone out once. Can you choose the line before you know which of the five reports is wrong? Write 03 for a measurement from 0 to 3 and 30 for its reverse.

**With an independent exact instrument**, 03 works. If restricted to the old lines, reserve one of 01, 02 and one of 13, 23. Once the reports identify the disputed pair, either line in that pair suffices.

Here is why that guarantee extends to *every* tie on this graph. Two different repairs with one wrong report each agree on all lines outside their two faults. Removing those lines must disconnect the graph. Otherwise the remaining paths from 0 fix all heights. The only cuts of size two isolate 0 or 3. In either case the higher solution adds the same positive amount $d$ on the side containing 3. All old lines across the cut point into that side. The low solution therefore has a report too high by $d$ on one crossing and the high solution has a report too low by $d$ on the other. There can be no third repair, since its fault and each of the first two would also have to form cuts. Both cuts occur in the examples, so reserving just one old line can fail.

**Now reuse an instrument.** Suppose each old line had its own instrument. Exactly one adds a constant signed bias, even on reversal. No other error intervenes. In each repair, subtract the repaired rise from the original reading to find that instrument’s bias. Add it to the rise on its new line. In the original survey the instrument from 13 repeats 7 on 13 under both repairs. On 01 it reports 3 or −2, settling the tie.

If you cannot identify the instrument, the bias can be zero or $+d$ in the low solution and zero or $-d$ in the high one. Both surveys have $d=5$.

| Direction | Possible readings at height 10 | Possible readings at height 15 |
|---|---|---|
| 03 | 10, 15 | 10, 15 |
| 30 | −10, −5 | −15, −20 |

Only **30** guarantees a decision in one trip for every tie. A line missing a cut can give the same correct reading in both repairs. A forward crossing admits both readings in both repairs. A reverse crossing separates the predictions because the higher site now gives the more negative rise, and its possible bias takes it farther away. Only 30 crosses both cuts backwards. If reversing also reverses the bias, that advantage vanishes.

### What if only forward trips are possible?

Choose distinct lines in advance from 01, 02, 03, 12, 13, 23. Each separate reading can be ambiguous. Which lists of readings can actually occur together?

* **Reuse the same unidentified instrument.** Subtract two readings to cancel the bias. For each cut you need a crossing and a noncrossing. Otherwise the two repairs can still agree on every reading. The five minimal choices are 01 with 13, 01 with 23, 02 with 13, 02 with 23, and 03 with 12. The first four cross opposite cuts. The last uses one line crossing both and one crossing neither. These exhaust the possibilities because any three distinct patterns of crossing the two cuts include a complementary pair.
* **Use different unidentified instruments without replacement.** To match a crossing, exactly one of the two proposed histories must put its faulty instrument there. Each history can do so once. Thus three crossings settle that cut. With at most two crossings and at most four trips, put one fault on each of two crossings, or use just one fault for a single crossing, and fill the rest with healthy instruments. With five trips every cut has at least two crossings and both faults must be used. Two crossings still allow a match. So the only guaranteed choice is the union of both sets of three crossings, **01, 02, 03, 13, 23**.
* **Allow arbitrary reuse and reassignment.** Either history can give the low solution’s entire list. Use healthy instruments in the low solution. In the high one use its faulty instrument on every crossing and a healthy one elsewhere.

Try this from the repository root. Each row returned by `transcripts` keeps the instrument assignments with the readings they produce. Compare the readings alone when the crew cannot identify the instruments.

```python
from benchmarks.run_benchmarks import survey_repairs, survey_choices

for report in [(3, 7, 7, 8, 4), (8, 7, 7, 3, 4)]:
    repairs = survey_repairs(report)
    print(survey_choices(repairs, device="unknown"))
    for rule in ("same", "distinct"):
        possible = [{values for devices, values in repair.transcripts(
            [(0, 3), (1, 2)], assignment=rule)} for repair in repairs]
        print(rule, possible[0].isdisjoint(possible[1]))
```

The pair 03 and 12 separates the repairs with the same instrument. With distinct instruments the two sets overlap. Keep the instrument rule with the answer.

### What if the equipment log is missing?

The reports on 01, 13, 02, 23, 12 are **3, 7, 7, 3, 7**. Both paths to the summit give 10. The crew brings back **−7** on 30. How high is site 3?

| How the reports were made | Heights | What went wrong | Repeat 12 with the returning instrument |
|---|---|---|---|
| Five devices as above | 0, 3, 7, 10 | The device on 12 adds 3. It returned on 30. | 7 |
| One device throughout | 0, 2, 6, 8 | It adds 1 on every line. On 12 someone also copied 5 as 7. | 5 |

Both accounts require exactly one original mistake, a bad instrument in the first or a nonzero copying error in the second. The single instrument can have any constant offset. Copy the new readings faithfully. **Repeat 12 before putting the instrument away.** A reading of 6 would rule out both accounts.

```python
from benchmarks.run_benchmarks import survey_return

reports = (3, 7, 7, 3, 7)
for trip in survey_return(reports, -7):
    print(trip.device, trip.repair.heights[3], trip.reading((1, 2)))
assert not survey_return(reports, -7, 6)
```

**Why does the extra trip work?** Call the original reports $a,b,c,d,e$ in that order. Write $T=a+b$, $D=T-c-d$ and $B=a+e-c$. With one device at offset $u$, each correctly copied two-edge route plus the honest return gives $3u$. At least one route was copied correctly. Subtract each proposed offset from all five reports and use the [same repair calculation](run_benchmarks.py). Keep only the heights predicting the actual return.

If $D=0$, only 12 can have been miscopied. Every $u$ except $B$ works before the return. The summit is $T-2u$ and 30 reads $3u-T$. In the five-device case the summit is $T$ and 30 reads either $-T$ or $B-T$ with $B\ne0$. At $-T$ the heights agree. At $B-T$ the shared device would have $u=B/3$. On 12 it gives $c-a+B/3$ while the faulty device gives $c-a+B$. The repeat distinguishes them however small the nonzero discrepancy.

If $D\ne0$, **30 already settles the heights**. For one device, the copying error is $D$ on 01 or 13, or $-D$ on 02 or 23. Correcting the triangle 01, 12, 02 gives offsets $B-D,B,B-D,B$ respectively. Thus the four predictions on 30 are

$$3B-T + D\,(-2,1,-3,0).$$

Five separate devices fit only if $B=0$ or $B=D$. Their predictions are $-T+D\,(0,1,2,-1)$. In either case the overlap is just $-T$ and $D-T$, with zero offset on the return and identical corrected heights in both accounts. The measurements can establish every height while leaving the equipment log unresolved.

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Bit-by-Bit Guide](../BIT_BY_BIT_GUIDE.md)** · **[Continuum Pillars](../CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md)**
<!-- COSMIC-NAV-BOTTOM -->
