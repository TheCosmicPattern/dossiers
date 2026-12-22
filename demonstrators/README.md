# Standalone Reference Demonstrators (`demonstrators/`)

<!-- COSMIC-NAV-TOP -->
> **[TheCosmicPattern](https://github.com/TheCosmicPattern/TheCosmicPattern)** › **[Overview](../README.md)** · **[Benchmarks](../benchmarks/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Bit-by-Bit Guide](../BIT_BY_BIT_GUIDE.md)** · **[Methods](../METHODS.md)**
<!-- COSMIC-NAV-TOP -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/cosmic_pattern_hero.svg">
  <source media="(prefers-color-scheme: light)" srcset="../assets/cosmic_pattern_hero_light.svg">
  <img alt="The Cosmic Pattern: Split-Exact Projections, De-Centered Parity Charts & Active Residual Inversion" src="../assets/cosmic_pattern_hero_light.svg" width="100%">
</picture>

[![Open Tour In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/TheCosmicPattern/dossiers/blob/main/notebooks/01_interactive_residual_tour.ipynb) [![Open Benchmarks In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/TheCosmicPattern/dossiers/blob/main/notebooks/02_applied_benchmarks_ml_mri_physics.ipynb)

Self-contained reference implementations in pure Python `3.9+` (standard library only, zero external dependencies, [Apache-2.0](../LICENSE)). Every file in `demonstrators/` has zero intra-repository imports and pairs typed functions (re-exported in [`../cosmic_pattern/`](../cosmic_pattern/README.md)) with a deterministic `main()` test suite using exact `int` and `fractions.Fraction` assertions.

Every module states two architectural invariants inline:
- `evaluation order`: which projection, centering, parity check, or coordinate chart executes first, and the exact defect when stages are reversed.
- `minimal interface`: the minimal bit, scalar, or boundary pin count required for exact reconstruction, together with explicit singular null-fiber and scope guards.

## Quickstart

```bash
# Run all 21 standalone demonstrators concurrently (or pass --sequential):
python3 -B -W error demonstrators/run_all.py

# Prove each of the 21 scripts executes alone in an empty temporary directory:
python3 -B -W error methodologies/cleanroom_and_sync_gate.py --standalone

# Run the 10-domain synthetic and exact-arithmetic benchmark suite:
python3 -B -W error benchmarks/run_benchmarks.py
```

## Demonstrator Index (`21` Standalone Modules)

**Can a motionless end reveal a moving string?** Run [the Green function demonstration](dirichlet_greens_carry_and_schur_memory.py). The first force trace is constant. The return gives a nonzero initial shape and velocity. [Change the support](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#what-if-the-string-is-already-moving) to see when that return disappears and where the energy goes.

### I. Discrete Number Theory, Prime Ideals, Green's Kernels & Relational Closure

| Domain | Script | Core Mechanism & Verified Result |
| :--- | :--- | :--- |
| Prime constants & ideal splitting | [`prime_constants_lenses_and_ideal_splitting.py`](prime_constants_lenses_and_ideal_splitting.py) | Dedekind–Kummer `PrimeIdeal` factorization, Kummer's valuation reagent $\beta$, Dedekind's 1878 essential index divisor $p=2$ ($x^3+x^2-2x+8$), exact $v_p(\Phi_n(b))$, top-prime peeling inverse of Euler's reciprocal mass $M(S) = \prod \frac{p}{p-1}$, unit-order census $T(n,k)$, and Cornacchia $169x^2+9y^2=p$ (with explicit primality non-speedup guard). |
| Collatz structural determination | [`collatz_seam_carry_and_horizon_bit.py`](collatz_seam_carry_and_horizon_bit.py) | Two's-complement parity transfer $T(x) = q_2 + r_2(x+1)$, $M(r)M(\bar{r})=3^L<4^L$, analytic $k=1,2$ exclusions across $\mathbb{Z}$, six-way equipoise collapse, Laws 9–11 (`+27/-5` $j=5$ carry-tower fault; `3x+q` zero-winding $\Delta_q = q\Delta_1 - \mu\lfloor qu/W\rfloor$), all-splits seam carry (`96.42%` led by $\mu_b\xi$), reverse-return density `< 12/25` (`2,233,499` mod-$3^{14}$ flags) & exact $\mathrm{popcount}(3m) - \mathrm{popcount}(m)$ mean/variance, 47-odd-run lower bound, and conditional cycle bounds ($L \le 17{,}087{,}914$ pos; $L \le 10{,}444{,}046$ neg; global closure above $\lvert x\rvert \le 2^{40}$ open). |
| Discrete Dirichlet Green's kernel | [`dirichlet_greens_carry_and_schur_memory.py`](dirichlet_greens_carry_and_schur_memory.py) | Cyclic carry-shift square $C(s)^2 = \frac{s}{2}T(s)$ with bounded-integer inverse $2s\,T_+(s)^{-1} = (I_{s-1}+J_{s-1})L_{s-1} \in \{-1..3\}$ and universal unit trace $\mathrm{tr}(T_+(s)^{-1}) = 1$ ($s \ge 2$), sparse Möbius quotient inverse, dynamic Schur crossing-trap unblinding, skew gyrator lag recovery, and Petersen `1+5+4` eigenprojectors. |
| Permuted sensor calibration | [`sensor_calibration_permutation_tomography.py`](sensor_calibration_permutation_tomography.py) | Closed-form $(H_r H_r^\top)^{-1}$ calibration (`30` $\mathbb{F}_2$ kernels vs. `840` rational projectors at $r=3$), `420`-state noncommutative 16-orbital $S_8$ Pasch scheme with exact Wedderburn $\mathrm{End}_{S_8}(\mathbb{C}^{420}) = \mathbb{C}^8 \oplus M_2(6,2) \oplus M_2(4,2,2)$ (rational Lagrange projectors, Steinberg degree-6 activation), carrier-free $(N, r)$ SNF & $\mathbb{Z}$-unimodular Catalan bases, IEEE-754 rounding-cell giant fiber ($> 2^{942}$), signed $S(3,4,8)$ `105 -> 14` flag chirality, base-shear recovery, and `7`-port `77/140/168` conservation arbitrage (`792/1,232` uniform). |
| Dual Fano planes & $\mathcal{F}_{b,p}$ | [`spectral_deconvolution_and_secded_stream.py`](spectral_deconvolution_and_secded_stream.py) | Sequence-valued finite field $\mathcal{F}_{b,p} \cong \mathbb{F}_p$ with string-rotation multiplication, binary/hex Plane-A trap ($2^k \bmod 7 \in \{1,2,4\}$ vs. decimal $10 \equiv 3 \pmod 7$) & base-$2$ pointwise affine Midy barrier vs. $d^2$ rank restoration ($b \ge 3$), all-odd-prime character law $\chi(ab^j)=\chi(a)(-1)^{Hj}$ across co-equal `[7,4,3]` Fano planes $A, B$ (`42 = 21+21`), all five structured nulls (2D Midy, Mask 61 $d_{\mathrm{vis}}=0 / c=2$, excised $\Sigma=14$, composite kernel $K_N$ / $\omega=0$, $X(G)=0 \iff \mathrm{Syl}_2 \cong C_2$), Midy `280/f` rank restoration (`4 -> 6`), and stereoscopic $(\Sigma,\Delta)$ phase recovery. |
| Projective Möbius & tropical roots | [`projective_mobius_tropical_and_cyclic_fixpoint.py`](projective_mobius_tropical_and_cyclic_fixpoint.py) | Three-trial $\mathrm{PGL}_2(\mathbb{Q})$ Möbius cross-ratio inversion, pivoted Werner–Thiele rational continued fractions, tropical $(\min,+)$ lower-hull crease root solver, schedule-confluent Knaster–Tarski cyclic fixpoint (`16,704 -> 1`), Asymmetric Operator Equipoise, and compensated Möbius cumulant regimes (`A > 0` gap preservation vs. `A < 0` skew reversal, mirror `54/x` sign-flip, exact rational Sturm certifier over $\mathbb{Q}[h]$, and 3-level minimal rational zero $N = 15$). |
| Deck observations | [`presentation_deck_hamming_instrument.py`](presentation_deck_hamming_instrument.py) | All 128 words, eight choices of parity position, 256 XOR and 88 AND results inside the code, and 45 assignments at seven unit loads with three contributors. At 72 addresses, opening a bundled observation changes the minimal selections from 27 to 52. |
| Polarized Horn & schema repair | [`relational_schema_repair_and_polarized_horn.py`](relational_schema_repair_and_polarized_horn.py) | Dual cocircuit obstruction census (`56` on `[7,4,3]`, `112` on `[8,4,4]`), complement-polarized zero-hallucination Horn closure $\iota(x) = (x, \mathbf{1}_n \oplus x)$ (`28/36 -> 0` false parity words), lossless-join split-view repair, and `16/16` $2\times 2$ Berkson collider minors ($\Delta = \det H$). |

### II. Stream Journaling, Lossless Weight Compression, Bitplane `GEMV` & `RoPE`

| Domain | Script | Core Mechanism & Verified Result |
| :--- | :--- | :--- |
| `[8,4,4]` streams & `GF(8)` ALU | [`non_von_neumann_epoch_and_untime_control.py`](non_von_neumann_epoch_and_untime_control.py) | Stateless `1.000x` 2-byte random-access `[8,4,4]` `EpochInverse` stream codec, `4096B` (`256 x 16B`) bit-selective router, non-reconstructing $\mathrm{GF}(8)^2\times\mathrm{GF}(2)$ bitwise `AND` / full-add / popcount (`0` word rebuilds), and `15/15` nonzero codeword arrival-jitter rescue (paired arrival-phase / syndrome check). |
| Lossless BF16 codecs & `pext8` | [`lossless_bf16_weight_compression.py`](lossless_bf16_weight_compression.py) | Reproduces `0x3157 -> 0xB57F` (`303.63x`) 4-bit sentinel corruption; implements fixed-stride `.rxp13` row winding (`13.125` bpw, $O(1)$ row seek), headerless Fano-Octave `[8,4,4]` packing (`11.36` bpw on synthetic weights vs. `11.98` `lzma`), and 8-bit `pext`/`pdep` orthogonal pair packing (`0` overhead). |
| Bitplane `GEMV` & sparse SwiGLU | [`multiply_free_quantized_matmul.py`](multiply_free_quantized_matmul.py) | Multiply-free bitplane `popcount(X_i & Y_j) << (i + j)` contraction (`0.0` drift across `24` column orders vs. `2.0` in `FP32` MAC), two-face carry-save remainder recovery on `(1, 1, 2^-41)`, 4-bit SwiGLU routing-sketch reuse (`5.13x` lower synthetic L2 error at `87.5%` skip), and 1-pass `ker(W_comp)` pullback. |
| Folded `RoPE` & `ResCarry` | [`rope_way_extrapolation_and_barycentric_kv.py`](rope_way_extrapolation_and_barycentric_kv.py) | Recursive flip-reverse folded rotary indexing (`0` OOD angles and `0` wall jumps to `131,072` positions; cross-wall parity `(k_1 ^ k_2) & 1`), Bayes-reverse head ownership $Q_{h,s}$ from softmax `(row_max, row_mass)` scalars, rational barycentric KV eviction, and `ResCarry` integration. |

### III. Medical Imaging `SVD`, Gauge Holonomy, Relativistic Lensing, QEC & Divided Differences

| Domain | Script | Core Mechanism & Verified Result |
| :--- | :--- | :--- |
| Gauge holonomy & cographic faults | [`nonabelian_gauge_holonomy_and_cographic_faults.py`](nonabelian_gauge_holonomy_and_cographic_faults.py) | Rational Hodge–Helmholtz split, Stoer–Wagner cographic cut-distance $d_{\min}(\ker_{\mathbb{Q}} C_{\mathrm{fund}}) = \lambda(G)$ exact 1- and 2-fault localization (`0` $L^2$ smearing), and float-free Cayley $\mathrm{SO}(3,\mathbb{Q})$ abelian-blind loop curvature + alternate-tree single-fault matrix recovery (`6/6` $K_4$ edges). |
| Ephemeris & two-plane lensing | [`relativistic_ephemeris_and_lensing_tomography.py`](relativistic_ephemeris_and_lensing_tomography.py) | Voyager 1 `16.022 h` one-light-day simultaneous-vs.-OWLT endpoint split, $(\partial_\omega - \omega^{-1})\omega^p = (p-1)\omega^{p-1}$ GR / magnetized cold-plasma separation, ordered two-plane lens Jacobian curl $A - A^\top = b[U_2, U_1] \ne 0$, and algebraic Tolman–Klein lapse/potential inversion. |
| Bose–Fermi QEC & Golay `[24,12,8]` | [`boson_fermion_stabilizer_and_symplectic_pauli.py`](boson_fermion_stabilizer_and_symplectic_pauli.py) | Order-6 symplectic 4-qubit `256 = 136 + 120` Pauli split, infinite-Fock Bose–Fermi stabilizer syndrome equivalence, wrapped photon-remainder thermometry, balanced-detector port-sum gain self-calibration, and Chiral Turyn Extended Binary Golay `[24,12,8]` (`4,096 = 2,325 + 1,771`, `759` octads). |
| Lattice torsion & overlap inverse | [`integer_lattice_torsion_solver.py`](integer_lattice_torsion_solver.py) | Five-class unimodular and Bockstein $p$-torsion solver ($\lvert\det L_{\mathrm{Fano}}\rvert = 24$), Composed Ambiguity Boundary $B_{R\circ p}(E)$ across `256` subsets, division-free $16\times 16$ unimodular inverse, dyadic `8+4+2+1=15` $\mathbb{Z}^{16}$ orbit resolvent, and singular $N=6k$ overlap inverse. |
| Confluent poles & cyclotomic test | [`coalescing_nodes_divided_differences.py`](coalescing_nodes_divided_differences.py) | Confluent Cauchy–Jacobi / Hankel recovery of unknown rational denominator poles at coalescing nodes (`0` rational error), `{0,1}` cyclotomic divided-difference binary classifier, anchor-free ternary carry-defect stencil, and censored Beta-moment boundary inversion. |
| Rectangular BBP SVD and motion | [Jacobi SVD](spiked_casorati_svd_and_fd_epoch_sieve.py) | Check $\eta^2=\theta^2 c_U^2 c_V^2=(y^2-\lambda_+^2)(y^2-\lambda_-^2)/y^2$, the 512 × 48 edge ratio and both regression directions on synthetic 36 × 12 patches. Compare sustained drift with isolated spikes. |
| Homographs, SI & `LingCode` | [`unicode_math_homograph_sanitizer.py`](unicode_math_homograph_sanitizer.py) | Lossless UTF-8 homograph separation (`P` vs. `Π` + PEP-3131 AST), unique cyclic-equivariant `[7,4,3]` linear section $q_{\mathrm{sec}}$ (`1` of `4096`), `ISO 80000-2` SI case-space disambiguation (`ms` vs. `Ms` vs. `m s`), MathML `U+2061..2064` recovery, and bijective 4-lane `LingCode` readhead. |
| Embedded-lens eversion & 5-class symmetry | [`hydrogen_embedded_lens_eversion.py`](hydrogen_embedded_lens_eversion.py) | Opposite-pole $\mathrm{PGL}_2$ Möbius QED/QCD lenses (`log10 Q_Landau = 92.51`, `Λ_5 = 87.83 MeV`), exact `S(3,4,8)` 8-scale hydrogen eversion (`757.34×` even vs. odd-split skew reversal), `SO(10)` 16-plet & anomaly lock (`k_Y = 5/3`, carrier-free `w = 3/8`), Nielsen spin/orbital magnetic vacuum lensing (`-12:1`), 2-loop `SYM/NONSYM/ASYM` metric flip, coupled Higgs/threshold/`N_g` scene (`96.93%` off-diagonal energy), exact `D_tri` / `det[H_u, H_d]` / Georgi–Jarlskog / GST / $\nu^c$ seesaw & `28/79` sphaleron relations, and 5-class `{SYM, ASYM, NONSYM, NONE, UNSYM}` differential tessellation (`10 SYM + 6 ASYM` bilinears, 2-species `SYM × ASYM → ASYM` transition dipole, unbounded `(3 + n_R)` seesaw). |
| Projection-artifact spectroscopy | [`projection_artifact_spectroscopy.py`](projection_artifact_spectroscopy.py) | Reversible $(\Sigma, \Delta)$ dual-channel readout (`42 -> 42` vs. `42 -> 14`, `30/30` $O(1)$ burst recoveries), $\mathbb{Z}/6\mathbb{Z}$ DFT mutually unbiased wave–particle duality, Midy/Bézout rank restoration (`4 -> 6`), dual Fano `42 = 21 + 21` Betti `(1,8,0)` invariance, cold-plasma dispersion separator $H_\omega$, `k <= v_p(W)` carry-cascade thresholds, Sylow-2 trichotomy, and bare-`137` CODATA separation (`1.714e6 sigma`). |

## Design Invariants

- **Zero External Dependencies**: Runs on macOS, Linux, and Windows under CPython `3.9` through `3.15+`.
- **Exact Reference Checks**: Every fast path is paired with arbitrary-precision `int` and `fractions.Fraction` assertions in `main()`.
- **Standalone Drop-In Parity**: Verified individually in empty temporary directories (`Gate E6`) so any single script can be copied into an external codebase under `Apache-2.0`.
