# Changelog

All notable changes to this repository are documented in this file.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Corrected
- The [presentation deck](PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md#which-distinctions-persist-while-the-description-changes) now compares all 72 addresses. The former seven-plus-three count did not establish a correspondence with the presentation headings. The arithmetic checks concern the code. The deck calculation retains every set of addresses that still coincide.

## [1.4.0] - 2026-11-20

### Added
- **Collatz Structural Determination, Six-Way Single-Scene Collapse, Laws 9–11 & Denjoy–Koksma Certificate (`demonstrators/collatz_seam_carry_and_horizon_bit.py` & Continuum Pillar 8)**: Added full executable verification of the word-order-independent global flow envelope and complement-product contraction $M(r)M(\bar{r}) = 3^L < 4^L = W^2$, all-length analytic cycle exclusions for $k = 1, 2$ across $\mathbb{Z}$ (`~(-1)=0, ~(-5)=4, ~(-17)=16`), six-way single-scene equipoise collapse with antipode ceiling identity $2\Delta = (2u+1) - F_r(2u+1)$ and single-ratio count $K = 3C/3^k$ (`27, 47, 63`), Law 9 time-indexed equipoise $\mu x_i = \mu g_i + \Delta Q_i$, **Law 10 column-carry fault split (`+27` vs. `-5` unison on $j = 0..4$, split at $j = 5$: `(3, 0, 2)` vs. `(3, 1, 1)`)**, **Law 11 / Theorem M zero-winding law $\Delta_q = q\Delta_1 - \mu\lfloor qu/W\rfloor$** separating $3x+1$ from $3x+q$ (`'1100'` fails for every odd $q \ge 7$ coprime to $6$; all `13` failing starts and `7` all-descending-tail witnesses of $3x+5$), the `47`-odd-run structural lower bound above $2^{40}$, and the sharp Denjoy–Koksma negative-cycle length bound $L \le 10{,}444{,}046$ alongside $L \le 17{,}087{,}914$ positive (conditional on $\lvert x\rvert \le 2^{40}$, with explicit scope guard on unconditional closure above $2^{40}$).
- **Physical `[7,4,3]` Presentation-Deck Instrument (`demonstrators/presentation_deck_hamming_instrument.py`, 19th Standalone Demonstrator)**: Exhaustive verification of the `16 x 8` periodic tiling over all `128` 7-bit words, `0x7F` antipodal basin fold (`16 -> 8` mirror pairs), butt/overlay carry-XOR bridge $u + v = (u \oplus v) + 2(u \mathbin{\&} v)$ (`256/256` linear XOR vs. `88/256` nonlinear carry AND codeword closure), closed Fano-line delimiter law `'[' (5), ',' (1), ']' (4)` ($5 \oplus 1 \oplus 4 = 0$), `[8,4,4]` 16-seat parity cube, and `7 + 3 = 10` interrogative decomposition (wired deterministically into `PRESENTATION/` generators with open axis-ordering scope guard).
- **Per-File Standalone Isolation Gate (`E6`) in `methodologies/cleanroom_and_sync_gate.py` & `make standalone`**: Copies every individual demonstrator `.py` file (`19/19`) alone into its own empty temporary directory (zero sibling files, zero repository tree, stripped environment) and executes `python3 -B -W error <script>.py`, guaranteeing 100% drop-in standalone executability alongside full GitHub synchronization.
- **Expanded `cosmic_pattern` Public API (`v1.4.0`)**: Exported `step_collatz`, `word_invariants`, `start_and_arrival`, `zero_winding_delta_q`, `law10_column_carry_trace`, `hamming7_syn`, `hamming7_basin`, and `hamming7_codewords` with runnable `doctest` and `unittest` coverage.

## [1.3.0] - 2026-11-18

### Added
- **Prime Constants, Dedekind–Kummer Ideal Splitting & Torus Lenses (`demonstrators/prime_constants_lenses_and_ideal_splitting.py` & Continuum Pillar 12)**: 18th standalone zero-dependency demonstrator and 12th parameter-free continuum pillar implementing Dedekind–Kummer `PrimeIdeal` decomposition, Kummer's 1847 valuation reagent $\beta$, Dedekind's 1878 cubic $x^3 + x^2 - 2x + 8$ at the essential index divisor $p = 2$ via Frobenius idempotents on the maximal order, closed-form cyclotomic valuations $v_p(\Phi_n(b))$ and Zsigmondy exceptions, the 5-prime decimal cyclotomic monoid $M_{\{3,7,11,13,37\}}$ (`278 -> 142,857`, `477 -> 999,999`) with top-prime peeling inverse of Euler's reciprocal mass $M(S)$, universal unit-group order census $T(n,k)$ and prime-delta bridge $D(p,k)$, the five $D = 3$ uniqueness locks (`{(2,3),(13,2),(25,2)}` $q$-ary Hamming–divisor contact, prime-democratic base `13`, `OMNI_MOD = 904,356,180` with $\varphi = 183,306,240$, 101-digit base-13 CRT prime, and recursive Lucas–Pratt witness tree for `8,543,957`), Cornacchia $O(\log^2 p)$ decomposition of $169x^2 + 9y^2$ (`200` geodesic vs. `9,392` void primes $\le 10^5$, paired with explicit no-speedup scope guards), and rank-`2 -> 3 -> 4` parity-check stratification + unique column-syndrome intertwiner $\Phi_{\mathrm{syn}}$ + centered fold $Q_o(T)$ + $p = 17$ cross-polytope sphere alignment + rational GLS prime-gap whitening.
- **Co-Equal Cross-Corpus Synthesis & Standalone Dossier Upgrades**: Upgraded `LAT-P`, `LAT-B`, `GR-pi`, `Field 03 · Arithmetic`, `PRES_05` (`Angulation & Lens`), `PRES_11` (`Locus`), `DIGIT-3`, `DIGIT-7`, `NUM-REPTEND-RADIX`, `Q_DOSSIER`, `MOD_DOSSIER`, `LINEAR_AND_ARITHMETIC_CONSTRUCTS_DOSSIER`, `GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER`, and `WHY_2026_WORLD_IMPACT_AND_CORPUS_SYNTHESIS.md` with self-contained derivations and zero primary-source hierarchy.

## [1.2.0] - 2026-11-18

### Added
- **Typed Python Library Facade (`cosmic_pattern/`)**: PEP 561 typed package (`py.typed`) with runnable `doctest` examples re-exporting core SVD shrinkage, framewise-displacement motion segmentation, lossless `bfloat16` compression, bitplane `GEMV`, `WAY`-folded `RoPE`, cographic fault localization, and `[8,4,4]` stream codecs.
- **Rectangular Spiked-Casorati SVD & Motion QC (`demonstrators/spiked_casorati_svd_and_fd_epoch_sieve.py`)**: Exact `Fraction` factorization $\eta_{\mathrm{GD}}(y)^2 = \theta_{\mathrm{spike}}(y)^2 c_U^2 c_V^2 = (y^2 - \lambda_+^2)(y^2 - \lambda_-^2)/y^2$, pure-stdlib Hestenes–Jacobi SVD benchmarks on low-SNR `VASO` and motion-corrupted fMRI patches (`BM-04`), and endian-independent `(octave_3, mantissa_4)` dual-plane `[8,4,4]` framewise-displacement segmentation.
- **Adaptive Light & Dark Scientific Vector Figures (`assets/*_light.svg` & `assets/*.svg`)**: Six deterministic vector phase portraits supporting GitHub `<picture>` `prefers-color-scheme` switching.
- **JOSS Software Paper (`paper/paper.md` & `paper/paper.bib`)**: Self-contained academic manuscript and BibTeX bibliography.
- **Standard GitHub Community & Developer Ergonomics**: `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `Makefile`, issue/PR templates, Dependabot configuration, and cross-OS CI matrix.
- **Clean-Room & Bidirectional Sync Gate (`methodologies/cleanroom_and_sync_gate.py`)**: Automated `tarfile` clean-room export verification and live count synchronization across documentation surfaces.

### Changed
- Removed five single-chart centrality assumptions across demonstrators and dossiers: odd-prime quadratic character law $\chi_p(ab^j) = \chi_p(a)(-1)^{Hj}$ across co-equal `[7,4,3]` Fano planes, composite terminal-kernel readout $K_N = \{r : m \mid b^N r\}$, `77 / 140 / 168` free-vs.-conserved parity arbitrage (`792 / 1,232` port uniformity), seating reading delta `rd` vs. codeword displacement, and rectangular $M \ne N$ Marchenko–Pastur shrinkage.
- Streamlined root `README.md` and `demonstrators/README.md` to use field-standard mathematical and engineering terminology without corpus-internal clause shorthand.

## [1.1.0] - 2026-11-10

### Added
- **10-Domain Quantitative Benchmark Suite (`benchmarks/run_benchmarks.py`)**: Head-to-head comparisons against `zlib`/`bz2`/`lzma`, `FP32` MAC, modulo-`L_0` `RoPE`, Moore–Penrose $L^2$ pseudoinverse fault estimation, and unpolarized Horn closure.
- **Zero-Setup Interactive Notebooks (`notebooks/`)**: Executable Colab/Binder tours generated and tested deterministically via `methodologies/generate_notebooks.py`.
- **Word–Implication–Scene Hygiene Auditor (`methodologies/word_implication_scene_immune.py`)**: Automated checks for disjoint mathematical definitions, simultaneous state equations, and rest-vs.-motion verb accuracy.

## [1.0.0] - 2026-10-21

### Added
- Initial release of the 139-role mathematical encyclopedia across 8 Functionality Fields, 33 finite-relation scenes, parameter-free continuum verifiers (`methodologies/general_mathematics_continuum.py`), and `Apache-2.0` licensing.
