---
title: 'The Cosmic Pattern: Split-Exact Residual Algorithms and Zero-Dependency Scientific Benchmarks in Python'
tags:
  - Python
  - coding theory
  - random matrix theory
  - neural network quantization
  - fMRI denoising
  - discrete mathematics
authors:
  - name: TheCosmicPattern
    affiliation: 1
affiliations:
  - name: Independent Researcher
    index: 1
date: 20 November 2026
bibliography: paper.bib
---

# Summary

Computational pipelines frequently apply a forward projection $q : K \twoheadrightarrow I$, select a section representative $s(q(x))$ with $q \circ s = \mathrm{id}_I$, and discard the kernel residual $r(x) = x - s(q(x))$ (modular remainders, arithmetic carries, alignment tails, parity coset leaders, singular-vector rotations, or graph cycle circulations). `the-cosmic-pattern` is a zero-dependency Python (`>= 3.9`) library, 21-module standalone reference suite, and 10-domain synthetic and exact-arithmetic benchmark harness built around the split-exact decomposition

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \underset{s}{\stackrel{q}{\rightleftarrows}} I \longrightarrow 0, \qquad x \;=\; s(q(x)) \;+\; \bigl(x - s(q(x))\bigr).$$

Retaining and inverting the omitted residual coordinate yields deterministic, standard-library implementations for lossless `bfloat16` neural weight packing, permutation-invariant bitplane inner products, boundary-continuous rotary position folding, rectangular Marchenko–Pastur singular-value shrinkage, cographic cut-distance fault localization, complement-polarized Horn closure, and number-theoretic verification.

# Statement of Need

Projection-only approximations introduce systematic errors across scientific computing and discrete algebra:

1. **Sub-byte quantization and non-associative accumulation**: Groupwise `bfloat16` block-exponent formats corrupt multi-octave outlier weights, while standard `FP32` multiply-accumulate (`MAC`) loops drop sub-ULP alignment tails and vary with summation order.
2. **Rectangular spiked-matrix shrinkage and motion thresholding in fMRI.** How much signal remains after denoising? For context see NORDIC [@Moeller2021], the VASO technical discussion [@Knudsen2023] and the subsequent study [@Knudsen2025]. We study the separate effects of matrix reconstruction loss and signal attenuation in a synthetic model. A second example asks how a per-frame displacement threshold [@Power2012; @Dosenbach2017] can miss sustained drift.
3. **Boundary tears, $L^2$ fault smearing, and parity hallucinations**: Modulo-$L_0$ rotary position wrapping [@Su2024] creates $2047$-step phase jumps at octave walls; Moore–Penrose $L^2$ pseudoinverses smear sparse edge faults across healthy graph edges; and unpolarized Horn closure [@Ganter1999] generates invalid parity implications.

`the-cosmic-pattern` provides readable reference implementations in the Python standard library (`0` third-party runtime dependencies), pairing each floating-point or bit-packed fast path with exact arbitrary-precision `int` or `fractions.Fraction` verification.

# Key Algorithms and Quantitative Benchmarks

Running `python3 benchmarks/run_benchmarks.py` reproduces ten deterministic synthetic and exact-arithmetic comparisons in under three seconds:

- **Lossless `bfloat16` weight packing (`BM-01`)**: Per-row 32-octave exponent winding (`.rxp13`, `13.125` bpw with $O(1)$ row access) and headerless 3-bit Fano-octave `[8,4,4]` packing compress `8,192` synthetic multi-octave weights losslessly to `11.36` bpw without Huffman or LZ tables, compared to `12.80` bpw (`zlib -9`), `12.28` bpw (`bz2 -9`), and `11.98` bpw (`lzma`) with `0` bit errors.
- **Associative bitplane contraction (`BM-02`)**: Regrouping inner products by bitplanes (`popcount(X_i & Y_j) << (i + j)`) and retaining carry-save alignment remainders yields `0.0` summation drift across all `24` column orders (vs. `2.0` drift in `FP32` `MAC`) and `5.13x` lower L2 error on a synthetic `87.5%`-skip SwiGLU benchmark using 4-bit routing sketches.
- **Rotary positions across windows (`BM-03`)**. For $p=kL+r$, the reflected index $f$ equals $r$ in even windows and $L-1-r$ in odd ones. The signed coordinate $(-1)^k f$ differs from $p$ by a window translation $kL+(k\bmod2)(L-1)$. Within each window this translation cancels from every lag. The synthetic comparison of relative inner products there had error below $10^{-14}$. At a boundary the local indices coincide while the original positions remain one step apart.
- **Rectangular shrinkage and motion (BM-04).** Combining the spike root [@Baik2005] with rectangular singular-vector overlaps [@BenaychGeorges2012] recovers the Frobenius-optimal shrinker [@Gavish2017], $\eta^2=\theta^2c_U^2c_V^2=(y^2-\lambda_+^2)(y^2-\lambda_-^2)/y^2$. Against hard thresholding on synthetic rank-three $36\times12$ patches (24 trials per condition), mean squared error falls 26.5% without motion and 29.7% with simulated motion. On the same clean trials, regressing the estimate on truth through zero gives mean slopes 0.9862 for hard thresholding and 0.7741 after shrinkage. Better reconstruction can accompany greater attenuation. The separate $512\times48$ example checks the analytical edge ratio. In a separate displacement test, all 60 drifting frames fall below 0.20 mm and none belongs to a calm epoch. A single 0.28 mm spike at frame 30 excludes frames 30–32 from the calm epochs, leaving 57 frames.
- **Cographic cut-distance fault localization and polarized Horn closure (`BM-05`, `BM-06`)**: Using Stoer–Wagner global min-cut $\lambda(G) = d_{\min}(\ker_{\mathbb{Q}} C_{\mathrm{fund}})$ [@Stoer1997] certifies exact sparse edge faults up to $\lfloor(\lambda(G)-1)/2\rfloor$ with `0` $L^2$ smearing, while complement polarization $\iota(x) = (x, \mathbf{1}_n \oplus x)$ removes all `28` (`[7,4,3]`) and `36` (`[8,4,4]`) unpolarized Horn parity hallucinations.
- **Algebraic and physical verification (`BM-07`–`BM-10`)**: Covers confluent Cauchy–Jacobi rational pole recovery [@DeBoor2005], Dedekind–Kummer prime-ideal splitting (including Dedekind's 1878 essential index divisor $p=2$) and Euler reciprocal-mass prime peeling, stateless `1.000x` `[8,4,4]` stream journaling, numerical semigroup genus invariants [@Sylvester1882], Collatz structural parity laws (with explicit scope guard on open unconditional closure above $\lvert x\rvert \le 2^{40}$), dispersive-gravitational plasma/lensing separation, and infinite-Fock Bose–Fermi stabilizer syndrome equivalence.

# Limitations and Scope

- **Synthetic microbenchmarks & real-checkpoint bridges**: `BM-01` through `BM-04` evaluate deterministic synthetic weight matrices, spiked Gaussian Casorati patches, and synthetic 60-frame motion traces inside this zero-dependency Python repository so every benchmark runs reproducibly offline in under three seconds. For production deployment, `shipping_pack/nordic_rectangular_bbp_shrink.m` defines a standalone MATLAB/Octave drop-in for `NORDIC` Casorati fMRI denoising (`BM-04`), while our companion LLM verification suite validates the same split-exact quantization, associative `GEMV`, and scale-heal laws on live `SmolLM2-135M-Instruct`, `Qwen3-0.6B-4bit`, and `DeepSeek-V2-Lite-Chat-4bit` `.safetensors` checkpoints.
- **Input-distribution dependence**: Headerless Fano-Octave `[8,4,4]` packing (`BM-01`) targets multi-octave distributions whose per-row exponents cluster within 7 octaves; uniform random 16-bit data expands due to the `0b111` escape prefix.
- **Sparse attention**. In `BM-03`, positions 0 and 4096 share both orientation and local index. Their relative translation accounts for the entire separation. Keeping that separation preserves the rotary comparison of unchanged vectors. Omitting intermediate keys can still change normalization, and omitting them during prefill can change the vectors themselves. The [benchmark](../benchmarks/README.md) derives the exact fixed-query deletion condition.
- **Pure-Python reference speed**: Modules prioritize mathematical clarity, exact rational verification, and zero dependencies over SIMD or GPU throughput; production deployments can use the drop-in MATLAB/Octave and C/ARM64 kernels noted above.

# Software Architecture and Reproducibility

The repository provides an installable typed package (`cosmic_pattern`), `21` zero-import standalone demonstrators (`demonstrators/`, each also tested alone inside an empty temporary directory via Gate `E6`), a 139-role mathematical reference archive (`FIELDS/01..08/`, `CONCEPTS/`, `PRESENTATION/`), six deterministic light/dark SVG figures (`methodologies/generate_visual_assets.py`), executable Colab/Binder notebooks (`notebooks/`), and an isolated tarball clean-room verifier (`methodologies/cleanroom_and_sync_gate.py`) tested across CPython `3.9` through `3.15` under [Apache-2.0](../LICENSE).

# References
