# Dossiers — Runnable Experiments & Reference Benchmarks in Relational Mathematics

> **Navigation:** [`TheCosmicPattern`](https://github.com/TheCosmicPattern/TheCosmicPattern) › [Scene Atlas: Changing participants](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#what-can-persist-through-a-change-of-participants) › **`dossiers`** · [`demonstrators/`](demonstrators/README.md) · [`benchmarks/`](benchmarks/README.md) · [`CONCEPTS/`](CONCEPTS/README.md) · [`FIELDS/`](FIELDS/README.md) · Peers: [`notes`](https://github.com/TheCosmicPattern/notes) · [`kernels`](https://github.com/TheCosmicPattern/kernels) · [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals) · [`axioms`](https://github.com/TheCosmicPattern/axioms) · [`relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction)

**Runnable applications of relational mathematics across `21` zero-dependency Python `3.9+` demonstrators, `10` head-to-head benchmarks (`BM-01`..`BM-10`), and `139` indexed symbol dossiers.** Each experiment varies the admitted relations to discern what the original measurement establishes, what it excludes, and what remains possible. A distinction attained in one experiment can become a condition in another. The demonstrators run standalone in an empty temporary directory with Python standard library alone. Each result keeps its own domain, hypotheses, and inverse.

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

> **Jump straight to runnable evidence (standard library only):** **[`benchmarks/README.md`](benchmarks/README.md)** (`BM-01`..`BM-10` head-to-head comparisons & baselines) · **[`shipping_pack/E3_SLAM_HOLONOMY_BRIEF.md`](shipping_pack/E3_SLAM_HOLONOMY_BRIEF.md)** (`0`-smearing graph & $\mathrm{SO}(3,\mathbb{Q})$ holonomy brief, `6/6` $K_4$ edges) · **[`demonstrators/README.md`](demonstrators/README.md)** (`21` cleanroom zero-import scripts) · **[`shipping_pack/E2_BOSE_FERMI_LETTER_BRIEF.md`](shipping_pack/E2_BOSE_FERMI_LETTER_BRIEF.md)** (even-cutoff bosonic QEC)

---

## 1. Outstanding Findings & Drop-In Matrix

Start with a question below. Run `python3 -B -W error benchmarks/run_benchmarks.py --json` for the ten synthetic comparisons and the time they took on your machine.

| Problem You Are Solving (`BM`) | Bottom-Line Verified Result & Baseline | Drop-In Script & Concept Hub |
| :--- | :--- | :--- |
| **Which survey line is wrong? Loop closure and SLAM (`BM-05`)** | In the [original survey](assets/README.md#which-line-would-you-remeasure), least squares shifts heights 3 and 7 to $29/8$ and $51/8$. Two single-error repairs keep both heights. [Which direction settles the tie?](benchmarks/README.md#which-way-should-the-surveyor-go) Greater connectivity lets the same cycle checks locate one faulty edge on $K_4$ and the tested pair on $K_6$. Ordered products recover all six single-edge rotation trials on $K_4$. | [Run the calculation](demonstrators/nonabelian_gauge_holonomy_and_cographic_faults.py) · [E3 brief](shipping_pack/E3_SLAM_HOLONOMY_BRIEF.md) · [Four-stage tomography](CONCEPTS/ALGEBRAIC_TOMOGRAPHY_4_STAGE_PIPELINE.md) |
| **Hallucinated parity words in binary Horn schemas (`BM-06`)** | Complement-polarized lifting $\iota(x) = (x, \mathbf{1}_n \oplus x)$ cuts false parity words from **`28` (`[7,4,3]`) and `36` (`[8,4,4]`) down to `0`** on these codes. The [proof for every positive width](benchmarks/README.md#bm-06) explains why. The demonstrator also includes `16/16` exact Berkson $\Delta = \det H$ checks. | [`relational_schema_repair_and_polarized_horn.py`](demonstrators/relational_schema_repair_and_polarized_horn.py) · [`7-Bit Dual Atlas`](CONCEPTS/DUAL_COORDINATE_7BIT_AND_SCRIPT_ATLAS.md) |
| **Biased SVD on rectangular fMRI / Casorati patches (`BM-04`)** | Exact rectangular Marchenko–Pastur BBP shrinkage cuts synthetic Casorati SVD MSE by **`26.5%` (clean) and `29.71%` (contaminated)** vs. hard thresholding across `24/24` patches, and flags `60/60` steady-drift frames missed by fixed `< 0.20 mm` cutoffs. | [`nordic_rectangular_bbp_shrink.m`](shipping_pack/nordic_rectangular_bbp_shrink.m) · [`spiked_casorati_svd_and_fd_epoch_sieve.py`](demonstrators/spiked_casorati_svd_and_fd_epoch_sieve.py) · [`Split-Exact Hub`](CONCEPTS/SPLIT_EXACT_QUOTIENT_SECTION_REMAINDER_HUB.md) |
| **`0/0` coalescing poles or Unicode homographs (`BM-07`)** | Confluent Cauchy–Jacobi Hankel inversion recovers coalescing rational poles at **`0` exact error** where divided differences hit `0/0` and Newton interpolation explodes to **`397.21`**, classifies `73/120` binary cyclotomic factors, and pairs with Unicode homograph sanitization. | [`coalescing_nodes_divided_differences.py`](demonstrators/coalescing_nodes_divided_differences.py) · [`unicode_math_homograph_sanitizer.py`](demonstrators/unicode_math_homograph_sanitizer.py) · [`Syntax & Equilibrium`](CONCEPTS/NOTATION_SYNTAX_ORDER_AND_EQUILIBRIUM_GUIDE.md) |
| **Non-associative FP32 drift or BF16 weight bloat (`BM-01`, `BM-02`)** | Headerless Fano-Octave `[8,4,4]` packs `8,192` synthetic BF16 weights to **`11.36` bpw** (`-0.63` below `lzma`, `0` bit errors, `0` entropy tables); bitplane contraction gives **`0.0` drift across `24` orders**; 4-bit SwiGLU cuts $L^2$ error **`5.13×`** at `87.5%` skip (real `SmolLM2-135M` C99 benchmarks live in [`kernels`](https://github.com/TheCosmicPattern/kernels)). | [`lossless_bf16_weight_compression.py`](demonstrators/lossless_bf16_weight_compression.py) · [`multiply_free_quantized_matmul.py`](demonstrators/multiply_free_quantized_matmul.py) · [`benchmarks/`](benchmarks/README.md) |
| **Apparent spectral/radix mysteries, binary/hex blind spots & rounding-cell sign collapse** | **The Great Inversion:** apparent projection zeros are evaluation-order errors (`Visible (d_j, Σ) ⊕ Relocated (c_j, Δ, z) = Exact State`). Every power-of-two radix (`2, 4, 8, 16, 256, 2^k`) satisfies $2^k \bmod 7 \in \{1, 2, 4\} = A$ (trapped on Fano Plane $A$, plus base-$2$ pointwise affine Midy barrier), whereas decimal $10 \equiv 3 \pmod 7$ exchanges $A \leftrightarrow B$ every step; **Mask 61** puts $100\%$ of its state into carries $c = (2,2,2,2,2,2)$ behind $d_{\mathrm{vis}} = (0,\dots,0)$; and early IEEE-754 binary64 rounding of $(k_1,\dots,k_4)$ opens a giant fiber $> 2^{942}$ flipping $\widehat{\mathrm{var}}(k_2)$ across $(-, 0, +)$. | [`spectral_deconvolution_and_secded_stream.py`](demonstrators/spectral_deconvolution_and_secded_stream.py) · [`projection_artifact_spectroscopy.py`](demonstrators/projection_artifact_spectroscopy.py) · [`sensor_calibration_permutation_tomography.py`](demonstrators/sensor_calibration_permutation_tomography.py) · [`projective_mobius_tropical_and_cyclic_fixpoint.py`](demonstrators/projective_mobius_tropical_and_cyclic_fixpoint.py) |
| **Embedded QED/QCD/EW gauge-lens eversion & 5-class `{SYM, ASYM, NONSYM, NONE, UNSYM}` tessellation** | Opposite-pole $\mathrm{PGL}_2$ Möbius lenses separate IR-free QED from UV-free QCD around `S(3,4,8)` hydrogen eversion (`757.34×`), lock `SO(10)` anomaly/hypercharge `k_Y = 5/3` & carrier-free `w = 3/8`, separate Nielsen `-12:1` spin/orbital magnetic vacuum lensing, and partition `10 SYM + 6 ASYM` Dirac/Majorana bilinears (`SYM × ASYM -> ASYM` transition dipole, unbounded `(3 + n_R)` seesaw). | [`hydrogen_embedded_lens_eversion.py`](demonstrators/hydrogen_embedded_lens_eversion.py) · [`Field 08 · Physics`](FIELDS/08_PHYSICS/00_PHYSICS_ATLAS.md) |
| **Odd Fock-cutoff bias, `128K` RoPE jumps, stream slips & sensor budgets (`BM-03`, `BM-08`, `BM-09`, `BM-10`)** | Even-cutoff thermal bosonic QEC matches finite fermionic syndromes with **`0` odd-cutoff bias**; `WAY`-folded RoPE spans `131,072` indices with no jump in the folded index at a boundary (`8/8` synthetic KV hits); stateless `1.000×` `EpochInverse` rescues **`15/15`** `[8,4,4]` slips; conservation trims a `10`-sensor budget to **`9`** alongside exact Wedderburn $\mathrm{End}_{S_8}(\mathbb{C}^{420}) = \mathbb{C}^8 \oplus M_2(6,2) \oplus M_2(4,2,2)$ (`144·P` integral, Steinberg $b(4,2,2) = 6$) and Sturm-certified Möbius cumulants. | [`boson_fermion_stabilizer_and_symplectic_pauli.py`](demonstrators/boson_fermion_stabilizer_and_symplectic_pauli.py) · [`E2 Brief`](shipping_pack/E2_BOSE_FERMI_LETTER_BRIEF.md) · [`rope_way_extrapolation_and_barycentric_kv.py`](demonstrators/rope_way_extrapolation_and_barycentric_kv.py) · [`OFFSET`](OFFSET/OFFSET_DOSSIER.md) · [`ORDER`](ORDER/ORDER_DOSSIER.md) · [`Field 08 · Physics`](FIELDS/08_PHYSICS/00_PHYSICS_ATLAS.md) |

---

<a id="2-try-it-in-two-seconds-zero-external-dependencies"></a>

## 2. Run the Checks

```bash
git clone https://github.com/TheCosmicPattern/dossiers.git
cd dossiers
make verify
```

`make verify` runs unit tests, all `21` demonstrators, all `10` benchmarks, continuum checks, audits, and a clean-room export that executes every demonstrator inside its own isolated temporary directory (`make standalone` runs just the isolated check).

Import directly from [`cosmic_pattern`](cosmic_pattern/README.md) (`python3 -m pip install .`) or copy any single file from [`demonstrators/`](demonstrators/README.md):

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

# 3. The local index repeats across a boundary. Keep its window too.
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

## 3. The Core Idea: Dissolving `ker` Into Three Complements & One Balanced Scene

A projection can preserve some distinctions and leave others unresolved. For a surjective homomorphism of abelian groups $q:K\to I$ and any section $s$ with $q\circ s=\mathrm{id}_I$, the retained residual satisfies

$$x=s(q(x))+\bigl(x-s(q(x))\bigr),\qquad x-s(q(x))\in\ker q.$$

The sequence splits as groups only when the section preserves addition; $\ker q$ is section-invariant while the residual value shifts with $s$. Across all `21` demonstrators, one evaluation-order inversion governs recovery — **Conservation of Spectral Information**:

$$\text{Visible Readout }(d_j, \Sigma) \;\oplus\; \text{Relocated Channel }(c_j, \Delta, z) \;=\; \text{Exact State }(U_j, r, s).$$

Applying nonlinear tap lifts ($f_j \mapsto 280/f_j$, or $d \mapsto d^2$ for $b \ge 3$), retaining carries $c_j$ and kernel pins $z$, pairing antisymmetric coboundary $\Delta$ alongside $\Sigma$, and keeping joint rational numerators before binary64 rounding prevents five structured nulls from masquerading as empty voids: (1) the 2D Midy even-DFT nullspace, (2) **Mask 61** ($d_{\mathrm{vis}} = (0,\dots,0)$ carrying $100\%$ of state in $c = (2,\dots,2)$, $U = (18,\dots,18)$), (3) the excised diagonal $\Sigma = 14$ across $42$ directed edges, (4) composite terminal kernels $K_N = \{r : m \mid b^N r\}$ and $\omega = 0$ Wieferich annihilators, and (5) the order-census XOR null $X(G) = 0 \iff \mathrm{Syl}_2(G) \cong C_2$ (all machine-checked across `190` bare-`Init` Lean 4 theorems in [`relational-distinction/lean/CROSS_KERNEL_MAP.md`](https://github.com/TheCosmicPattern/relational-distinction/blob/main/lean/CROSS_KERNEL_MAP.md)). Full synthesis, **Three-Axis De-Centering** (Base, Prime/Dimension $d = 3$, and Local Unitary vs. Euler Zeta), and the **Observable ↔ Relocated-Dual Map** live in [`WHY_2026_WORLD_IMPACT_AND_CORPUS_SYNTHESIS.md`](WHY_2026_WORLD_IMPACT_AND_CORPUS_SYNTHESIS.md). Three complement readings recur across the `21` scripts:

1. **Window / 9s complement** ($(s - 1) - h$, $\mathtt{0x7F} \oplus c = 127 - c$): reflects inside a fixed window $\{0, \dots, s-1\}$.
2. **Period / All's complement** ($s - t$, $(-x) \bmod 2^w$): reflects across the full period $s$, removing wrap jumps ($u(s, t) = t(s-t)$).
3. **Whole's complement** ($K \setminus H(x; J)$, zero-sum balance $T(s, r, h_0) = -\sum_{h \ne h_0} T(s, r, h)$): radix-free, pinning any missing entry from the surrounding balance.

On an 8-bit register or odometer, Window and Period disagree by the exact `+1` carry (`-(-128) = -128` when dropped), while Whole's complement resolves the balance with no numeral base at all. Full derivations and the ten foundational symbol roles (`MOD`, `Q`, `VINCULUM`, `UNDERSCORE`, `OFFSET`, `ORDER`, `PRESENTATION`, `R`, `RESIDUAL`, `NOMINAL`) live in [`CONCEPTS/SPLIT_EXACT_QUOTIENT_SECTION_REMAINDER_HUB.md`](CONCEPTS/SPLIT_EXACT_QUOTIENT_SECTION_REMAINDER_HUB.md) and [`NOMINAL/NOMINAL_DOSSIER.md`](NOMINAL/NOMINAL_DOSSIER.md).

---

## 4. How the Ten Benchmarks Connect to Peer Repositories

The [benchmark guide](benchmarks/README.md) gives the equations, baselines and failure cases. Follow each comparison to the related software or proof below.

| Benchmark Group | Peer Repository & Shared Artifact |
| :--- | :--- |
| **`BM-01`, `BM-02`** *(BF16 packing, FP32 bitplane contraction, 4-bit SwiGLU)* | Real `SmolLM2-135M-Instruct` C99 measurements in [`kernels`](https://github.com/TheCosmicPattern/kernels) |
| **`BM-03`, `BM-08`** *(`WAY`-folded RoPE, stateless `EpochInverse` stream recovery)* | Standalone C99 stream header `epoch_stream.h` in [`kernels`](https://github.com/TheCosmicPattern/kernels) |
| **`BM-04`, `BM-07`, `BM-09`, `BM-10`** *(BBP shrinkage, confluent poles, even-cutoff QEC, sensor budgets)* | See the [B3 proof route](shipping_pack/B3_SYMPY_CONFLUENT_AUDIT.md), [Octave implementation](shipping_pack/nordic_rectangular_bbp_shrink.m) and E2 letter. Compare the related work in [`notes`](https://github.com/TheCosmicPattern/notes) |
| **`BM-05`, `BM-06`** *(cycle-syndrome SLAM / $\mathrm{SO}(3,\mathbb{Q})$ cuts, complement-polarized Horn)* | Byte-identical `E3` letter in [`notes`](https://github.com/TheCosmicPattern/notes); quadratic circuits & Horn in [`p-vs-np`](https://github.com/TheCosmicPattern/p-vs-np) |

---

## 21 Standalone Reference Demonstrators (`demonstrators/`)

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
| [`dirichlet_greens_carry_and_schur_memory.py`](demonstrators/dirichlet_greens_carry_and_schur_memory.py) | Cyclic carry-shift square $C(s)^2 = \frac{s}{2}T(s)$ with universal unit-trace inverse $\mathrm{tr}(T_+(s)^{-1}) = 1$, sparse Möbius quotient inverse, dynamic Schur memory, and Petersen `1+5+4` projectors. |
| [`spectral_deconvolution_and_secded_stream.py`](demonstrators/spectral_deconvolution_and_secded_stream.py) | String-rotation finite field $\mathcal{F}_{b,p} \cong \mathbb{F}_p$, odd-prime character law $\chi(ab^j)=\chi(a)(-1)^{Hj}$ across co-equal `[7,4,3]` Fano planes (`42 = 21+21`), and composite readout kernel $K_N$. |
| [`prime_constants_lenses_and_ideal_splitting.py`](demonstrators/prime_constants_lenses_and_ideal_splitting.py) | Dedekind–Kummer ideal splitting, Dedekind's 1878 essential index divisor $p=2$, cyclotomic valuations $v_p(\Phi_n(b))$, top-prime peeling of Euler's reciprocal mass, unit-order census $T(n,k)$, and Cornacchia $169x^2+9y^2=p$. |
| [`relational_schema_repair_and_polarized_horn.py`](demonstrators/relational_schema_repair_and_polarized_horn.py) | Dual cocircuit obstruction census (`56` on `[7,4,3]`, `112` on `[8,4,4]`), zero-hallucination complement-polarized Horn closure, lossless-join split-view repair, and `16/16` Berkson minors. |
| [`projective_mobius_tropical_and_cyclic_fixpoint.py`](demonstrators/projective_mobius_tropical_and_cyclic_fixpoint.py) | Three-trial $\mathrm{PGL}_2(\mathbb{Q})$ Möbius inversion, pivoted Werner–Thiele continued fractions, tropical $(\min,+)$ crease root solver, and schedule-confluent Knaster–Tarski cyclic fixpoint. |
| [`integer_lattice_torsion_solver.py`](demonstrators/integer_lattice_torsion_solver.py) | Five-class unimodular and Bockstein $p$-torsion solver ($\lvert\det L_{\mathrm{Fano}}\rvert = 24$), Composed Ambiguity Boundary $B_{R\circ p}(E)$, $16\times 16$ unimodular inverse, and singular $N=6k$ overlap inverse. |
| [`coalescing_nodes_divided_differences.py`](demonstrators/coalescing_nodes_divided_differences.py) | Confluent Cauchy–Jacobi rational pole recovery at coalescing nodes (`0` error), `{0,1}` cyclotomic divided-difference classifier, ternary carry-defect stencil, and censored Beta-moment inversion. |
| [`presentation_deck_hamming_instrument.py`](demonstrators/presentation_deck_hamming_instrument.py) | Exact `16 x 8` `[7,4,3]` periodic tiling over all `128` words, `0x7F` `16 -> 8` basin fold, carry-XOR bridge (`256/256` linear XOR vs. `88/256` nonlinear AND closure), and Fano delimiter line `[ , ]`. |
| [`unicode_math_homograph_sanitizer.py`](demonstrators/unicode_math_homograph_sanitizer.py) | Lossless UTF-8 homograph separation (`P` vs. `Π` + PEP-3131 AST), unique cyclic-equivariant `[7,4,3]` section $q_{\mathrm{sec}}$, `ISO 80000-2` SI case-space disambiguation, and 4-lane `LingCode` parser. |
| [`hydrogen_embedded_lens_eversion.py`](demonstrators/hydrogen_embedded_lens_eversion.py) | Opposite-pole $\mathrm{PGL}_2$ Möbius QED/QCD lenses, `S(3,4,8)` hydrogen eversion, `SO(10)` 16-plet & anomaly lock (`k_Y = 5/3`, carrier-free `w = 3/8`), Nielsen spin/orbital magnetic vacuum lensing (`-12:1`), 2-loop `SYM/NONSYM/ASYM` metric flip, coupled Higgs/threshold/`N_g` scene (`96.93%` off-diagonal energy), exact `D_tri` / `det[H_u, H_d]` / Georgi–Jarlskog / GST / $\nu^c$ seesaw & `28/79` sphaleron relations, and 5-class `{SYM, ASYM, NONSYM, NONE, UNSYM}` differential tessellation. |
| [`projection_artifact_spectroscopy.py`](demonstrators/projection_artifact_spectroscopy.py) | Reversible $(\Sigma, \Delta)$ dual-channel readout (`42 -> 42` vs. `42 -> 14`), $\mathbb{Z}/6\mathbb{Z}$ DFT mutually unbiased duality, Midy/Bézout restoration (`4 -> 6`), dual Fano Betti `(1,8,0)`, cold-plasma separator $H_\omega$, carry-cascade thresholds, Sylow-2 trichotomy, and bare-`137` CODATA separation. |

Rather than browsing root folders, open the hub matching your resolution:

| Hub | What Lives There | Open Directly |
| :--- | :--- | :--- |
| **21 Standalone Demonstrators** | Standard-library scripts across computing, imaging, surveying, physics, algebra, logic and notation, verified individually in empty tempdirs (`Gate E6`) | **[`demonstrators/README.md`](demonstrators/README.md)** · `python3 demonstrators/run_all.py` |
| **10 Head-to-Head Benchmarks & Drop-Ins** | Exact `BM-01`..`BM-10` harnesses, MATLAB/Octave [`nordic_rectangular_bbp_shrink.m`](shipping_pack/nordic_rectangular_bbp_shrink.m), `E2`/`E3` briefs, Colab/Binder notebooks, and JOSS manuscript [`paper/paper.md`](paper/paper.md) | **[`benchmarks/README.md`](benchmarks/README.md)** · **[`shipping_pack/`](shipping_pack/)** · **[`notebooks/`](notebooks/)** |
| **30 Cross-Domain Concept Hubs** | `Split-Exact Hub`, `12` continuum pillars, `4-Stage Tomography`, `7-Bit Dual Atlas`, `Syntax & Equilibrium Guide`, and 4 ISO standards (`MathML`, `ISO 80000-2`, `X3D`, `STEP B-Rep`) | **[`CONCEPTS/README.md`](CONCEPTS/README.md)** · **[`BIT_BY_BIT_GUIDE.md`](BIT_BY_BIT_GUIDE.md)** |
| **8 Scientific Fields & 139 Symbol Roles** | All `139` indexed symbol/role dossiers (`165` documents in the [named inventory](00_PROGRAM_PLAN.md)) right-scoped across `Relations`, `Logic`, `Arithmetic`, `Numerals & Codes`, `Notation`, `Description`, `LingCode`, and `Physics` | **[`FIELDS/README.md`](FIELDS/README.md)** · **[`ALPHABET_DOSSIER_INDEX.md`](ALPHABET_DOSSIER_INDEX.md)** |
| **Methods, Scope & Verification Gates** | Exact verification pipeline (`M6`/`M10` sync + `E1..E7` cleanroom), standing ledger, and reproducible CLI explorer | **[`METHODS.md`](METHODS.md)** · **[`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md)** |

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

## Scope, Hypotheses & Non-Claims

Every algorithm here operates under explicit hypotheses (these are specific comparisons, not blanket guarantees for arbitrary production workloads):
- **Synthetic vs. real checkpoints (`BM-01`..`BM-04`):** `BM-01`..`BM-04` run on deterministic synthetic benches rather than clinical DICOM archives or production LLM checkpoints; see [`kernels`](https://github.com/TheCosmicPattern/kernels) for real `SmolLM2-135M-Instruct` C99 measurements.
- **Exponent clustering (`BM-01`):** Fano-Octave `[8,4,4]` beats `lzma` when per-row exponents cluster within 7 octaves; uniform random 16-bit data expands above `16` bpw due to the `0b111` escape prefix.
- **Which position repeats in BM-03?** At a window boundary, 2047 and 2048 both fold to 2047. Their original separation is still one. Positions 0 and 4096 both fold to 0 with the same direction. Recovering their separation requires the window numbers or equivalent evidence. [Try the calculation](assets/README.md).
- **Collatz finite scope:** [`collatz_seam_carry_and_horizon_bit.py`](demonstrators/collatz_seam_carry_and_horizon_bit.py) verifies exact finite identities, `3x + q` falsifiers, and conditional $|x| \le 2^{40}$ cycle bounds; carrier-free pure-order structure and classical trajectory standing live in [`collatz`](https://github.com/TheCosmicPattern/collatz) and [`relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction).
- **Cornacchia lens (`prime_constants_lenses_and_ideal_splitting.py`):** $169x^2 + 9y^2 = p$ classifies splitting primes algebraically and does not replace Miller–Rabin for general primality testing.

---

## Peer Repositories, Citation & License

Part of [`TheCosmicPattern`](https://github.com/TheCosmicPattern) — working alongside [`relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction) (bare-`Init` Lean 4 core · [`CROSS_KERNEL_MAP.md`](https://github.com/TheCosmicPattern/relational-distinction/blob/main/lean/CROSS_KERNEL_MAP.md)), [`axioms`](https://github.com/TheCosmicPattern/axioms), [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals), [`kernels`](https://github.com/TheCosmicPattern/kernels), [`mathlint`](https://github.com/TheCosmicPattern/mathlint) (spacing & homograph checks), and [`notes`](https://github.com/TheCosmicPattern/notes) (E2 and E3 letters and related proofs).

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

Released under [Apache-2.0](LICENSE) with Section 3 patent grant and [`NOTICE`](NOTICE) prior-art disclosure. See [`CITATION.cff`](CITATION.cff), [`CONTRIBUTING.md`](CONTRIBUTING.md), [`OUTSIDE_REPORTS.md`](OUTSIDE_REPORTS.md), [`SECURITY.md`](SECURITY.md), [`CHANGELOG.md`](CHANGELOG.md), and [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md). *(Maintainer provenance & build specs: [`00_PROGRAM_PLAN.md`](00_PROGRAM_PLAN.md), [`ARCHITECTURE_AND_BIDIRECTIONAL_SYNC.md`](ARCHITECTURE_AND_BIDIRECTIONAL_SYNC.md), [`CROSS_DOSSIER_SYNTHESIS_AND_EVOLUTION_LEDGER.md`](CROSS_DOSSIER_SYNTHESIS_AND_EVOLUTION_LEDGER.md).)*

[Explore connected scenes](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#what-can-persist-through-a-change-of-participants) · [Workshop Root (`TheCosmicPattern`)](https://github.com/TheCosmicPattern/TheCosmicPattern)
