# The Cosmic Pattern — The Residual Dossiers

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cosmic_pattern_hero.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/cosmic_pattern_hero_light.svg">
  <img alt="The Cosmic Pattern: Seam-Carry Phase Portrait, Dual Projective Fano Planes, 128K WAY-Folded RoPE, and Rectangular Marchenko-Pastur BBP Shrinkage" src="assets/cosmic_pattern_hero_light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://github.com/TheCosmicPattern/dossiers/actions/workflows/verify.yml"><img src="https://img.shields.io/badge/CI-Verify%20(Python%203.9--3.15)-047857" alt="Verify CI"></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/dependencies-zero%20(stdlib%20only)-0284c7" alt="Zero Dependencies"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0-475569" alt="License: Apache-2.0"></a>
  <a href="paper/paper.md"><img src="https://img.shields.io/badge/paper-JOSS%20manuscript-6d28d9" alt="JOSS Paper"></a>
  <a href="https://colab.research.google.com/github/TheCosmicPattern/dossiers/blob/main/notebooks/01_interactive_residual_tour.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open Tour In Colab"></a>
  <a href="https://colab.research.google.com/github/TheCosmicPattern/dossiers/blob/main/notebooks/02_applied_benchmarks_ml_mri_physics.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open Benchmarks In Colab"></a>
  <a href="https://mybinder.org/v2/gh/TheCosmicPattern/dossiers/HEAD?labpath=notebooks%2F01_interactive_residual_tour.ipynb"><img src="https://mybinder.org/badge_logo.svg" alt="Launch Binder"></a>
</p>

**Why this exists:** Across medical imaging, long-context ML, robotics/SLAM, quantum simulation, formal logic, and numerical analysis, pipelines spend enormous complexity patching single-view failures — hard SVD cutoffs that bias rectangular MRI patches, $L^2$ solvers that smear one broken link across healthy sensors, RoPE modulo jumps past context length, odd Fock-cutoff bias, and `0/0` pole blowups. Rather than patching the foreground summary with heuristic regularization, these demonstrators invert the canceled cross-reading coordinate directly.

**Checkable in `< 2.2 s` (`make verify` / `make standalone`):** `19` zero-import Python `3.9+` demonstrators (each verified alone in an empty temporary directory) and `10` deterministic head-to-head benchmarks:

- **Checkable gains over standard baselines (`benchmarks/run_benchmarks.py`):** `-26.5%` / `-29.7%` MSE on rectangular Casorati SVD (`BM-04`), `11.36` bpw headerless BF16 packing with `0` bit errors (`BM-01`), `0.0` drift across `24` orders (`BM-02`), `0` out-of-distribution RoPE wall jumps to `131,072` tokens (`BM-03`), exact `1`- and `2`-fault graph recovery with zero $L^2$ smear (`BM-05`), `0` hallucinated parity words in complement-polarized Horn closure (`BM-06`), and `0` rational pole error at coalescing `0/0` nodes (`BM-07`) — cross-checked against arbitrary-precision `int`/`Fraction` identities and mapped across `139` symbol dossiers.
- **Explicit boundaries & where analogies stop:** synthetic benchmark domains are separated from raw clinical/production checkpoints, uniform random data expands above `16` bpw under Fano-Octave escape prefixes, cross-wall `WAY`-RoPE requires the octave parity index $k$, and algebraic Collatz bounds are separated from single-carrier trajectory status (`## Scope, Tradeoffs & Non-Claims`).

---

## Start With Your Problem (1-Click Map)

| If you are fighting… | Run / Drop In | Read the Residual Dossier |
| :--- | :--- | :--- |
| **Biased SVD on rectangular fMRI / Casorati patches** | [`nordic_rectangular_bbp_shrink.m`](shipping_pack/nordic_rectangular_bbp_shrink.m) + [`spiked_casorati_svd_and_fd_epoch_sieve.py`](demonstrators/spiked_casorati_svd_and_fd_epoch_sieve.py) | [`Split-Exact Hub`](CONCEPTS/SPLIT_EXACT_QUOTIENT_SECTION_REMAINDER_HUB.md) |
| **Non-associative FP32 drift or BF16 weight bloat** | [`lossless_bf16_weight_compression.py`](demonstrators/lossless_bf16_weight_compression.py) + [`multiply_free_quantized_matmul.py`](demonstrators/multiply_free_quantized_matmul.py) | [`MOD`](MOD/MOD_DOSSIER.md) · [`Q`](Q/Q_DOSSIER.md) · [`RESIDUAL`](RESIDUAL/RESIDUAL_DOSSIER.md) |
| **RoPE wall jumps past context length or KV eviction drift** | [`rope_way_extrapolation_and_barycentric_kv.py`](demonstrators/rope_way_extrapolation_and_barycentric_kv.py) | [`OFFSET`](OFFSET/OFFSET_DOSSIER.md) · [`ORDER`](ORDER/ORDER_DOSSIER.md) |
| **L² SLAM smearing a single corrupted loop-closure edge** | [`nonabelian_gauge_holonomy_and_cographic_faults.py`](demonstrators/nonabelian_gauge_holonomy_and_cographic_faults.py) + [`E3 Brief`](shipping_pack/E3_SLAM_HOLONOMY_BRIEF.md) | [`R`](R/R_DOSSIER.md) · [`4-Stage Tomography`](CONCEPTS/ALGEBRAIC_TOMOGRAPHY_4_STAGE_PIPELINE.md) |
| **Odd Fock-cutoff bias in bosonic QEC simulators** | [`boson_fermion_stabilizer_and_symplectic_pauli.py`](demonstrators/boson_fermion_stabilizer_and_symplectic_pauli.py) + [`E2 Brief`](shipping_pack/E2_BOSE_FERMI_LETTER_BRIEF.md) | [`Field 08 · Physics`](FIELDS/08_PHYSICS/00_PHYSICS_ATLAS.md) |
| **0/0 coalescing poles, Horn hallucinations, or Unicode math homographs** | [`coalescing_nodes_divided_differences.py`](demonstrators/coalescing_nodes_divided_differences.py) · [`relational_schema_repair_and_polarized_horn.py`](demonstrators/relational_schema_repair_and_polarized_horn.py) · [`unicode_math_homograph_sanitizer.py`](demonstrators/unicode_math_homograph_sanitizer.py) | [`7-Bit Dual Atlas`](CONCEPTS/DUAL_COORDINATE_7BIT_AND_SCRIPT_ATLAS.md) · [`Syntax & Equilibrium`](CONCEPTS/NOTATION_SYNTAX_ORDER_AND_EQUILIBRIUM_GUIDE.md) |

---

## Quickstart & Python API

```bash
git clone https://github.com/TheCosmicPattern/dossiers.git
cd dossiers

# Optional install (exposes `cosmic_pattern` and the CLI entry points; zero third-party runtime deps):
python3 -m pip install .

# Run unit tests, doctests, all 19 standalone demonstrators, and the 10-domain benchmark suite:
make verify

# Prove each of the 19 demonstrators runs alone in an empty temp directory (zero sibling files):
make standalone
```

Functions can be imported from [`cosmic_pattern`](cosmic_pattern/README.md) or copied directly as a single file from [`demonstrators/`](demonstrators/README.md):

```python
from fractions import Fraction
from cosmic_pattern import (
    bbp_forward_y_sq_rational,
    bbp_frobenius_shrinker_sq_rational,
    dual_plane_fd_epoch_segment,
    euler_reciprocal_mass,
    pdep8,
    peel_prime_set_from_euler_mass,
    pext8,
    way_fold_position,
    way_unfold_position,
)

# 1. Exact rectangular Marchenko-Pastur / BBP singular-value shrinkage (M=16, N=9, sigma^2=1, theta^2=16):
y_sq = bbp_forward_y_sq_rational(Fraction(16), Fraction(1), 16, 9)               # 50
eta_sq = bbp_frobenius_shrinker_sq_rational(y_sq, Fraction(49), Fraction(1))     # 49/50
assert (y_sq, eta_sq) == (Fraction(50), Fraction(49, 50))

# 2. Endian-independent dual-plane [8,4,4] framewise-displacement (FD) motion segmentation:
fd_mm = [0.015] * 24 + [0.190] * 24
assert len(dual_plane_fd_epoch_segment(fd_mm)["epochs"]) >= 2

# 3. Boundary-continuous WAY-folded RoPE indexing across octave walls (L0 = 2048):
k_oct, w_way, p_fold, sigma = way_fold_position(2048, l0_window=2048)
assert (k_oct, p_fold, sigma) == (1, 2047, -1) and way_unfold_position(k_oct, p_fold, 2048) == 2048

# 4. Orthogonal 8-bit parallel bit extract / deposit with zero selector-bit overhead:
u, mask = 0b11010110, 0b01010101
assert (pdep8(pext8(u, mask), mask) | pdep8(pext8(u, (~mask) & 0xFF), (~mask) & 0xFF)) == u

# 5. Unique top-prime peeling inverse of reduced rational Euler reciprocal mass prod(p / (p - 1)):
mass = euler_reciprocal_mass((3, 7, 11, 13, 37))                                  # 37037/17280
assert mass == Fraction(37037, 17280) and peel_prime_set_from_euler_mass(mass) == (3, 7, 11, 13, 37)
```

---

## The Core Idea: Dissolving `ker` Into Three Complements & One Balanced Scene

Rather than treating a projection kernel as an opaque "leftover subspace," these dossiers derive it directly from **what the rest of the declared whole excludes and balances**:

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \underset{s}{\stackrel{q}{\rightleftarrows}} I \longrightarrow 0, \qquad x \;=\; s(q(x)) \;+\; \bigl(x - s(q(x))\bigr).$$

Across discrete arithmetic, coding theory, and physics, three distinct complements never collapse into one — and their pairwise disagreements are where carries, cocycles, and measurable residuals live:

1. **Window / 9s Complement** ($(s - 1) - h$, $9 - d$, $\mathtt{0x7F} \oplus c = 127 - c$): reflects inside a fixed finite window $\{0, \dots, s-1\}$ ($0 \leftrightarrow s-1$).
2. **Period / All's Complement** ($s - t$, $(r - h) \bmod s$, $(-x) \bmod 2^w$): reflects across the full period $s$ ($0 \leftrightarrow 0$), removing wrap jumps ($`u(s, t) = t(s-t)`$).
3. **Whole's Complement** ($K \setminus H(x; J)$, zero-sum balance $`T(s, r, h_0) = -\sum_{h \ne h_0} T(s, r, h)`$): scene-relative and radix-free, pinning every coordinate directly from the rest of the declared whole.

On a 10-digit odometer or an 8-bit register, Window and Period disagree by the exact `+1` carry (`-(-128) = -128` when dropped), while Whole's complement pins a missing entry from the surrounding balance with no numeral base at all. That same three-way split — what is ruled out of the scene ($K \setminus H$), what two readings fail to tell apart ($`\overline{E}_q`$), and how a mirror reflection moves ($V$) — is unified in `relational-distinction` under $`\mathcal{S}_V(r) = \lVert P_- r\rVert^2`$ and expanded into five complements and eight typed absences in `axioms` (`Axiom I.5`).

The ten foundational dossiers inspect ten co-present faces of this single balance: [`MOD`](MOD/MOD_DOSSIER.md) (window position) and [`Q`](Q/Q_DOSSIER.md) (period count) meet at the fraction/overbar hinge ([`VINCULUM`](VINCULUM/VINCULUM_DOSSIER.md), binding repeating periods like $0.\overline{142857}$, grouped numerators `(a + b)/c`, and turnaround valleys `dv = 0`), bind addressable slots through [`UNDERSCORE`](UNDERSCORE/UNDERSCORE_DOSSIER.md), transport without a fixed origin via [`OFFSET`](OFFSET/OFFSET_DOSSIER.md), track non-commuting composition in [`ORDER`](ORDER/ORDER_DOSSIER.md), strip layout bias in [`PRESENTATION`](PRESENTATION/PRESENTATION_DOSSIER.md), survive as [`R`](R/R_DOSSIER.md) and [`RESIDUAL`](RESIDUAL/RESIDUAL_DOSSIER.md), and close in standing zero-sum balance at [`NOMINAL`](NOMINAL/NOMINAL_DOSSIER.md) (`lhs - rhs = 0`). **Nominal equilibrium is structural invariance, not numerology** — every identity has zero free parameters, scales parameter-free across arbitrary moduli and dimensions, and pairs with an explicit failing twin (see [`NOMINAL/NOMINAL_DOSSIER.md`](NOMINAL/NOMINAL_DOSSIER.md) §4b).

---

## Reference Benchmarks (`benchmarks/`)

Run `python3 -B -W error benchmarks/run_benchmarks.py` (`< 2.2 s`) to reproduce all ten deterministic synthetic and exact-arithmetic benchmarks ([`benchmarks/README.md`](benchmarks/README.md)):

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/benchmark_dominance_and_phase.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/benchmark_dominance_and_phase_light.svg">
  <img alt="Head-to-Head Benchmarks: Lossless BF16 Compression, Framewise-Displacement Motion Sieving, and Cographic Fault Localization" src="assets/benchmark_dominance_and_phase_light.svg" width="100%">
</picture>

| ID | Domain | Baseline | Split-Exact Method | Verified Result (Deterministic Test Bench) |
| :--- | :--- | :--- | :--- | :--- |
| `BM-01` | BF16 weight compression | `zlib -9` (`12.80` bpw), `lzma` (`11.98` bpw) | Headerless Fano-Octave `[8,4,4]` & `.rxp13` | `11.36` bpw on 8,192 synthetic multi-octave weights (`0` bit errors, `0` tables) |
| `BM-02` | Associative `GEMV` & SwiGLU | `FP32` MAC (`2.0` order drift) & zero-fill top $k$ | Bitplane `popcount` + carry-save tail + 4-bit sketch | `0.0` drift across `24` orders; `5.13x` lower synthetic L2 error at `87.5%` skip |
| `BM-03` | `128K` `RoPE` & `KV` eviction | Modulo $`L_0`$ jump (`2047`) & hard `KV` drop | `WAY`-folded `RoPE` + softmax LSE $`Q_{h,s}`$ + `ResCarry` | `0` OOD angles to `131,072` tokens; `8/8` synthetic multi-clause recall |
| `BM-04` | Rectangular Casorati `SVD` & `FD` | Hard MP cutoff ($S < \lambda_+ \to 0$) & `0.20 mm` `FD` | Rectangular BBP $\eta_{\mathrm{GD}} = \theta c_U c_V$ + `[8,4,4]` sieve | `-26.5%` / `-29.7%` MSE on synthetic `512x48` patches; catches `0.19 mm` drift |
| `BM-05` | Graph faults & gauge holonomy | Moore–Penrose $L^2$ pseudoinverse (`(29/8, 51/8)`) | Stoer–Wagner $d_{\min} = \lambda(G)$ + Cayley $\mathrm{SO}(3,\mathbb{Q})$ | Exact `(3, 7)` 1- & 2-fault recovery (`0` smearing) + `6/6` $K_4$ fault matrices |
| `BM-06` | Horn closure & schema repair | Unpolarized AND-Horn (`28` & `36` false words) | Complement lift $\iota(x) = (x, \mathbf{1}_n \oplus x)$ | `0` hallucinated parity words on every binary relation; `16/16` $\Delta = \det H$ |
| `BM-07` | Confluent rational poles | Divided differences (`397.21` pole error) | Confluent Cauchy–Jacobi Hankel + `{0,1}` $\Phi_n$ test | `0` rational pole error at coalesced nodes; `73/120` binary $\Phi_n$ classified |
| `BM-08` | Stream journaling & jitter | `2.0x` parity bloat & `15/15` missed slips | `1.000x` 2-byte `EpochInverse` + `aft ^ un` retiming | `1.000x` ratio, $O(1)$ 2-byte seek, `15/15` nonzero `[8,4,4]` codeword slips caught |
| `BM-09` | Multi-radix parity & $\mathcal{F}_{b,p}$ | Single-plane $b=2^k$ & unguarded $b^N-1$ sum | Odd-prime $\chi(ab^j)=\chi(a)(-1)^{Hj}$ + $K_N$ guard | `45,644` $\chi$-orbit checks, `42 = 21 + 21` dual planes, exact $K_N$ boundary |
| `BM-10` | Sensor calibration arbitrage | Unconstrained `10`-sensor panel | `77 / 140 / 168` arbitrage + $b' = b + mh$ shear | `9` sensors suffice under conservation (`792/1,232` uniform, `0` hub bias) |

---

## 19 Standalone Reference Demonstrators (`demonstrators/`)

Each script in [`demonstrators/`](demonstrators/README.md) runs with zero intra-repository imports via `python3 demonstrators/<script>.py` (or concurrently via `python3 demonstrators/run_all.py`):

### Machine Learning, Quantization & Computer Arithmetic

| Module | Summary |
| :--- | :--- |
| [`lossless_bf16_weight_compression.py`](demonstrators/lossless_bf16_weight_compression.py) | Fixed-stride `.rxp13` row winding (`13.125` bpw, $O(1)$ row access), headerless Fano-Octave `[8,4,4]` packing (`11.36` bpw on synthetic weights), and 8-bit `pext`/`pdep` pair packing. |
| [`multiply_free_quantized_matmul.py`](demonstrators/multiply_free_quantized_matmul.py) | Associative bitplane `popcount` dot products (`0.0` permutation drift), two-face carry-save remainder recovery on `(1, 1, 2^-41)`, and 4-bit SwiGLU routing-sketch reuse. |
| [`rope_way_extrapolation_and_barycentric_kv.py`](demonstrators/rope_way_extrapolation_and_barycentric_kv.py) | Flip-reverse `WAY`-bit `RoPE` folding (`0` wall jumps to `131,072` tokens), Bayes-reverse head ownership $Q_{h,s}$ from softmax LSE scalars, and `ResCarry` KV eviction. |
| [`non_von_neumann_epoch_and_untime_control.py`](demonstrators/non_von_neumann_epoch_and_untime_control.py) | Stateless `1.000x` `[8,4,4]` `EpochInverse` stream codec ($O(1)$ 2-byte seek), `4096B` bit-selective router, table-free $\mathrm{GF}(8)^2 \times \mathrm{GF}(2)$ trace ALU, and `15/15` codeword slip rescue. |

### Medical Imaging, Networks, Quantum Stabilization & Physics

| Module | Summary |
| :--- | :--- |
| [`spiked_casorati_svd_and_fd_epoch_sieve.py`](demonstrators/spiked_casorati_svd_and_fd_epoch_sieve.py) | Exact rational rectangular BBP identity $\eta_{\mathrm{GD}}(y)^2 = \theta_{\mathrm{spike}}^2 c_U^2 c_V^2 = (y^2-\lambda_+^2)(y^2-\lambda_-^2)/y^2$ with pure-stdlib Jacobi SVD and dual-plane `[8,4,4]` `FD` motion sieving. |
| [`nonabelian_gauge_holonomy_and_cographic_faults.py`](demonstrators/nonabelian_gauge_holonomy_and_cographic_faults.py) | Rational Hodge–Helmholtz split, Stoer–Wagner cographic cut-distance $d_{\min}(\ker_{\mathbb{Q}} C_{\mathrm{fund}}) = \lambda(G)$ sparse fault repair, and rational Cayley $\mathrm{SO}(3,\mathbb{Q})$ loop holonomy. |
| [`relativistic_ephemeris_and_lensing_tomography.py`](demonstrators/relativistic_ephemeris_and_lensing_tomography.py) | Voyager 1 `16.022 h` one-light-day endpoint split, $(\partial_\omega - \omega^{-1})$ GR/magnetized-plasma separation, two-plane lens Jacobian curl $b[U_2, U_1]$, and algebraic Tolman–Klein inversion. |
| [`boson_fermion_stabilizer_and_symplectic_pauli.py`](demonstrators/boson_fermion_stabilizer_and_symplectic_pauli.py) | Order-6 symplectic 4-qubit `256 = 136 + 120` Pauli split, infinite-Fock Bose–Fermi syndrome equivalence, homodyne port-sum gain calibration, and Extended Binary Golay `[24,12,8]`. |
| [`sensor_calibration_permutation_tomography.py`](demonstrators/sensor_calibration_permutation_tomography.py) | Closed-form $(H_r H_r^\top)^{-1}$ calibration (`30` $\mathbb{F}_2$ kernels vs. `840` rational projectors at $r=3$), `420`-state noncommutative Pasch scheme, and `77/140/168` conservation arbitrage. |

### Discrete Mathematics, Algebra, Relational Logic & Syntax

| Module | Summary |
| :--- | :--- |
| [`collatz_seam_carry_and_horizon_bit.py`](demonstrators/collatz_seam_carry_and_horizon_bit.py) | Two's-complement parity transfer, $M(r)M(\bar{r})=3^L<4^L$, analytic $k=1,2$ exclusions, six-way equipoise collapse, Laws 9–11 (`+27/-5` fault; `3x+q` falsifiers), 47-run floor, and conditional cycle bounds ($L \le 17{,}087{,}914$ pos; $L \le 10{,}444{,}046$ neg). |
| [`dirichlet_greens_carry_and_schur_memory.py`](demonstrators/dirichlet_greens_carry_and_schur_memory.py) | Cyclic carry-shift square $C(s)^2 = \frac{s}{2}T(s)$ with universal unit-trace inverse $\operatorname{tr}(T_+(s)^{-1}) = 1$, sparse Möbius quotient inverse, dynamic Schur memory, and Petersen `1+5+4` projectors. |
| [`spectral_deconvolution_and_secded_stream.py`](demonstrators/spectral_deconvolution_and_secded_stream.py) | String-rotation finite field $\mathcal{F}_{b,p} \cong \mathbb{F}_p$, odd-prime character law $\chi(ab^j)=\chi(a)(-1)^{Hj}$ across co-equal `[7,4,3]` Fano planes (`42 = 21+21`), and composite readout kernel $K_N$. |
| [`prime_constants_lenses_and_ideal_splitting.py`](demonstrators/prime_constants_lenses_and_ideal_splitting.py) | Dedekind–Kummer ideal splitting, Dedekind's 1878 essential index divisor $p=2$, cyclotomic valuations $v_p(\Phi_n(b))$, top-prime peeling of Euler's reciprocal mass, unit-order census $T(n,k)$, and Cornacchia $169x^2+9y^2=p$. |
| [`relational_schema_repair_and_polarized_horn.py`](demonstrators/relational_schema_repair_and_polarized_horn.py) | Dual cocircuit obstruction census (`56` on `[7,4,3]`, `112` on `[8,4,4]`), zero-hallucination complement-polarized Horn closure, lossless-join split-view repair, and `16/16` Berkson minors. |
| [`projective_mobius_tropical_and_cyclic_fixpoint.py`](demonstrators/projective_mobius_tropical_and_cyclic_fixpoint.py) | Three-trial $\mathrm{PGL}_2(\mathbb{Q})$ Möbius inversion, pivoted Werner–Thiele continued fractions, tropical $(\min,+)$ crease root solver, and schedule-confluent Knaster–Tarski cyclic fixpoint. |
| [`integer_lattice_torsion_solver.py`](demonstrators/integer_lattice_torsion_solver.py) | Five-class unimodular and Bockstein $p$-torsion solver ($\lvert\det L_{\mathrm{Fano}}\rvert = 24$), Composed Ambiguity Boundary $B_{R\circ p}(E)$, $16\times 16$ unimodular inverse, and singular $N=6k$ overlap inverse. |
| [`coalescing_nodes_divided_differences.py`](demonstrators/coalescing_nodes_divided_differences.py) | Confluent Cauchy–Jacobi rational pole recovery at coalescing nodes (`0` error), `{0,1}` cyclotomic divided-difference classifier, ternary carry-defect stencil, and censored Beta-moment inversion. |
| [`presentation_deck_hamming_instrument.py`](demonstrators/presentation_deck_hamming_instrument.py) | Exact `16 x 8` `[7,4,3]` periodic tiling over all `128` words, `0x7F` `16 -> 8` basin fold, carry-XOR bridge (`256/256` linear XOR vs. `88/256` nonlinear AND closure), and Fano delimiter line `[ , ]`. |
| [`unicode_math_homograph_sanitizer.py`](demonstrators/unicode_math_homograph_sanitizer.py) | Lossless UTF-8 homograph separation (`P` vs. `Π` + PEP-3131 AST), unique cyclic-equivariant `[7,4,3]` section $q_{\mathrm{sec}}$, `ISO 80000-2` SI case-space disambiguation, and 4-lane `LingCode` parser. |

---

## Scope, Tradeoffs & Non-Claims

Every algorithm in this repository operates under explicit mathematical hypotheses:

- **Synthetic benchmarks (`BM-01`..`BM-04`)**: Compression (`11.36` bpw on `8,192` weights), SwiGLU sketch reuse (`5.13x`), and rectangular Casorati `SVD` (`-26.5%` / `-29.7%` MSE on `512 x 48` spiked patches) are measured on deterministic synthetic test matrices and synthetic 60-frame `FD` traces, not raw clinical DICOM archives or production LLM checkpoints.
- **BF16 compression distribution (`BM-01`)**: Headerless Fano-Octave `[8,4,4]` packing gains over `lzma` when per-row exponents concentrate within 7 octaves (typical of neural weights). On uniform random 16-bit data, the `0b111` escape prefix expands the stream above 16 bpw.
- **Cross-wall `WAY`-RoPE indexing (`BM-03`)**: Folding eliminates out-of-distribution angles and boundary jumps at $p = k L_0$ and preserves exact relative inner products within each octave. Attention across an octave wall requires retaining the octave/parity index $k$ to distinguish mirrored slots.
- **Collatz scope**: This demonstrator verifies the finite-length identities, analytic $k=1,2$ exclusions, Law 10/11 falsifiers, and conditional $\lvert x\rvert \le 2^{40}$ cycle bounds ($L \le 17{,}087{,}914$ pos; $L \le 10{,}444{,}046$ neg) algebraically. In the scene-determination register, alternate rules and the $n = 0$ mirror are dissolved nonsymmetrically in sibling repositories `collatz` and `relational-distinction` (via unrestricted pure-order uniqueness and the uniform `-2` $2$-adic complement-carry defect); start-free variable-word trajectory exhaustion above $\lvert x\rvert \le 2^{40}$ is tracked separately in the single-carrier register.
- **Torus quadratic-form lens (`prime_constants_lenses_and_ideal_splitting.py`)**: Cornacchia's $169x^2 + 9y^2 = p$ decomposition is an exact number-theoretic classifier of splitting primes; it does not provide a faster general-purpose primality test than Miller–Rabin.

---

## Complement & Whole Across One Affine Run

For an $L$-step affine parity run taking $u + Wq$ to $v + Mq$ with binary scale $W = 2^L$, ternary scale $M = 3^k$, mass $\mu = W - M$, path offset $C = Wv - Mu$, and complement offset $Z = C + \mu$:

| Object | Complement | Whole |
| :--- | :--- | :--- |
| Integer $x \in \mathbb{Z}$ | $\sim x = -1 - x$ | $x + (\sim x) = -1$ |
| Least start $u \in [0, W)$ | $\bar{u} = W - 1 - u$ | $u + \bar{u} = W - 1$ |
| Arrival $v \in [0, M)$ | $\bar{v} = M - 1 - v$ | $v + \bar{v} = M - 1$ |
| Bit remainder $r_j \in \{0, 1\}$ | $1 - r_j$ | $1$ |
| Descent $\Delta = u - v$ | $\bar{\Delta} = \bar{u} - \bar{v}$ | $\Delta + \bar{\Delta} = \mu = (W - 1) - (M - 1)$ |
| Offset $C$ on $-1$ ($W\Delta = \mu u - C$) | Offset $Z$ on $0$ ($W\bar{\Delta} = \mu\bar{u} + Z$) | $Z - C = \mu$ |
| Gap $g \notin \langle W, M \rangle$ | Member $F - g \in \langle W, M \rangle$ | Frobenius number $F = WM - W - M$ |

---

## How This Repository Is Organized (Pick Your Layer)

This repository is the **applied handbook, standalone demonstrator suite, and symbol-by-symbol reference** inside [`TheCosmicPattern`](https://github.com/TheCosmicPattern) — staged alongside [`relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction) (unified monograph and `139`-theorem Lean 4 kernel), [`axioms`](https://github.com/TheCosmicPattern/axioms) (first-principles zero-float relational axioms), [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals) (everyday residual diagnostics), [`collatz`](https://github.com/TheCosmicPattern/collatz) (carrier-free pure-order $3x+1$ dynamics), [`kernels`](https://github.com/TheCosmicPattern/kernels) (C99 exact weight kernels), [`Rubicon`](https://github.com/TheCosmicPattern/Rubicon), [`prismatic-lens`](https://github.com/TheCosmicPattern/prismatic-lens), [`notes`](https://github.com/TheCosmicPattern/notes), and [`mathlint`](https://github.com/TheCosmicPattern/mathlint).

You do not need to dig through all 47 root entries—pick the layer that matches what you want:

| Layer | Start here |
| :--- | :--- |
| **1. Run & Read First** *(everyday entry)* | [`demonstrators/`](demonstrators/README.md) (`19` standalone zero-import scripts) · [`benchmarks/`](benchmarks/README.md) (`10` head-to-head suites) · [`BIT_BY_BIT_GUIDE.md`](BIT_BY_BIT_GUIDE.md) · [`notebooks/`](notebooks/) |
| **2. Drop-Ins, Methods & Concept Hubs** *(deep reference)* | [`METHODS.md`](METHODS.md) · [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) · [`Split-Exact Hub`](CONCEPTS/SPLIT_EXACT_QUOTIENT_SECTION_REMAINDER_HUB.md) · [`7-Bit Dual Atlas`](CONCEPTS/DUAL_COORDINATE_7BIT_AND_SCRIPT_ATLAS.md) · [`Syntax & Equilibrium`](CONCEPTS/NOTATION_SYNTAX_ORDER_AND_EQUILIBRIUM_GUIDE.md) · [`4-Stage Tomography`](CONCEPTS/ALGEBRAIC_TOMOGRAPHY_4_STAGE_PIPELINE.md) · [`shipping_pack/`](shipping_pack/) (`nordic_rectangular_bbp_shrink.m`, `E2`/`E3` briefs) · [`paper/paper.md`](paper/paper.md) |
| **3. Symbol Dossiers & Topic Fields** *(on-demand lookup)* | `MOD/`, `Q/`, `R/`, `RESIDUAL/`, `VINCULUM/`, `OFFSET/`, `ORDER/`, `UNDERSCORE/`, `PRESENTATION/`, `NOMINAL/` · [`FIELDS/README.md`](FIELDS/README.md) · [`ALPHABET_DOSSIER_INDEX.md`](ALPHABET_DOSSIER_INDEX.md) *(139 roles)* · [`12 continuum verifiers`](CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md) |
| **4. Build Specs, Governance & Provenance** *(for auditors/maintainers)* | [`00_PROGRAM_PLAN.md`](00_PROGRAM_PLAN.md) · [`ARCHITECTURE_AND_BIDIRECTIONAL_SYNC.md`](ARCHITECTURE_AND_BIDIRECTIONAL_SYNC.md) · [`CROSS_DOSSIER_SYNTHESIS_AND_EVOLUTION_LEDGER.md`](CROSS_DOSSIER_SYNTHESIS_AND_EVOLUTION_LEDGER.md) · [`WHY_2026_WORLD_IMPACT_AND_CORPUS_SYNTHESIS.md`](WHY_2026_WORLD_IMPACT_AND_CORPUS_SYNTHESIS.md) · [`ECOSYSTEM_OUTREACH_AND_PR_PLAYBOOK.md`](ECOSYSTEM_OUTREACH_AND_PR_PLAYBOOK.md) · [`MANUAL_JARGON_AND_COINAGE_DICTIONARY.md`](MANUAL_JARGON_AND_COINAGE_DICTIONARY.md) *(archival glossary)* · [`CONTRIBUTING.md`](CONTRIBUTING.md) · [`CHANGELOG.md`](CHANGELOG.md) · [`SECURITY.md`](SECURITY.md) |

---

## Citation & License

```bibtex
@software{TheCosmicPattern2026CosmicPattern,
  author  = {{TheCosmicPattern}},
  title   = {The Cosmic Pattern: Split-Exact Mathematics, Residual Tomography, and Zero-Dependency Demonstrators},
  version = {1.4.0},
  year    = {2026},
  url     = {https://github.com/TheCosmicPattern/dossiers},
  license = {Apache-2.0}
}
```

Released under the [Apache License, Version 2.0](LICENSE) with Section 3 patent grant and [`NOTICE`](NOTICE) prior-art disclosure. See [`CITATION.cff`](CITATION.cff), [`CONTRIBUTING.md`](CONTRIBUTING.md), [`OUTSIDE_REPORTS.md`](OUTSIDE_REPORTS.md), and [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).
