# The Cosmic Pattern — The Residual Dossiers

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/TheCosmicPattern/dossiers/main/assets/cosmic_pattern_hero.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/TheCosmicPattern/dossiers/main/assets/cosmic_pattern_hero_light.svg">
    <img src="https://raw.githubusercontent.com/TheCosmicPattern/dossiers/main/assets/cosmic_pattern_hero_light.svg" alt="The Cosmic Pattern: Exact Phase Portraits of Seam Carries, Dual Projective Fano Planes, WAY-Bit RoPE, and Rectangular Marchenko-Pastur BBP Shrinkage" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/TheCosmicPattern/dossiers/actions/workflows/verify.yml"><img src="https://img.shields.io/badge/CI-Verify%20(Python%203.9--3.15)-047857" alt="Verify CI"></a>
  <a href="https://colab.research.google.com/github/TheCosmicPattern/dossiers/blob/main/notebooks/01_interactive_residual_tour.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open Tour in Colab"></a>
  <a href="https://colab.research.google.com/github/TheCosmicPattern/dossiers/blob/main/notebooks/02_applied_benchmarks_ml_mri_physics.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open Benchmarks in Colab"></a>
  <a href="https://github.com/TheCosmicPattern/dossiers/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-Apache--2.0-blue" alt="Apache-2.0"></a>
</p>

**The Residual Dossiers** are zero-dependency Python (`3.9+`, standard library only) reference implementations, exact rational/integer verifiers, and witness-backed specifications across mathematics, physics, and computing. Every dossier restores what one-way projections discard — showing that what standard algebra labels $\ker(q; s)$ is simply **what the rest of the balanced whole fixes by exclusion and zero-sum conservation** ($T(s, r, h_0) = -\sum_{h \ne h_0} T(s, r, h)$, $\mathrm{Allowed}_q(y) = U(R) \setminus N(R)$) across **Window / 9s**, **Period / All's**, and **Whole's** complements:

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \underset{s}{\stackrel{q}{\rightleftarrows}} I \longrightarrow 0, \qquad x \;=\; s(q(x)) \;+\; \bigl(x - s(q(x))\bigr).$$

Every module pairs fast floating-point or bit-packed algorithms with arbitrary-precision `int` and `fractions.Fraction` verification and executes standalone in an empty directory with zero external packages.

---

## Complement and Whole Across One Affine Run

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

## Six Identities Verified in Under `0.05 s`

```python
import itertools

# 1. 7-bit 0x7F complement involution on ASCII operators and uppercase letters
assert [(ch, chr(0x7F ^ ord(ch))) for ch in "QRPTABC"] == [
    ("Q", "."), ("R", "-"), ("P", "/"), ("T", "+"), ("A", ">"), ("B", "="), ("C", "<")
]

# 2. Two's-complement parity transfer: ~x = -1 - x derives T(x) = (3x + 1)/2 without external constants
for x in range(-100, 101):
    q, r = divmod(x, 2)
    h = q if r == 0 else (~x) // 2
    assert (x - h) == (x // 2 if r == 0 else (3 * x + 1) // 2)

# 3. Zero-Mass Couple over all 2^L parity words: sum(2^L - 3^k) == 0, sum(C) == L * 4^(L - 1)
def run_class(bits):
    u = v = 0; W = M = 1
    for b in bits:
        if (v & 1) != b: u += W; v += M
        W *= 2; v = (3 * v + 1) // 2 if b else v // 2
        if b: M *= 3
    return W, M, u, v, W * v - M * u

for L in range(1, 7):
    ws = list(itertools.product((0, 1), repeat=L))
    assert sum((1 << L) - 3 ** sum(w) for w in ws) == 0
    assert sum(run_class(w)[4] for w in ws) == L * (4 ** (L - 1))

# 4. All-splits seam carry (Delta_r = Delta_a + Delta_b + mu_a*eta + mu_b*xi) & horizon-bit selector
W, M, u, v, C = run_class((1, 1, 1, 0, 1, 0, 0))  # x_0 = 7 -> x_7 = 5
assert (W, M, u, v, C) == (128, 81, 7, 5, 73) and (((C + M * u) >> 7) & 1) == (v & 1)

# 5. F_2 vs Q permutation split of rank-3 Hamming check H_3 (30 F_2 kernels vs 840 rational Q_sigma)
H3 = [[(j >> b) & 1 for j in range(1, 8)] for b in range(3)]
assert len({frozenset(sum(row[p[k]] << k for k in range(7)) for row in H3)
            for p in itertools.permutations(range(7))}) == 840

# 6. Zero-multiply GF(2^3) coset contraction (0 inner-loop multiplications)
x, p, w = [3, 1, 4, 1, 5, 9, 2, 6], [1, 3, 2, 7, 1, 0, 3, 2], [0, 5, 7, 2, 11, 13, 17, 19]
assert sum(x[k] * (0 if p[k] == 0 else w[p[k]]) for k in range(8)) == sum(
    w[c] * sum(x[k] for k in range(8) if p[k] == c) for c in range(1, 8)) == 126
```

---

## Standalone Demonstrators & Benchmarks (`demonstrators/` · `benchmarks/`)

Self-contained `Python 3.9+` scripts (`21` standalone reference modules, tested individually in empty temp directories via Gate `E6`; `10` synthetic and exact-arithmetic benchmarks in [`benchmarks/`](https://github.com/TheCosmicPattern/dossiers/blob/main/benchmarks/README.md)):

- [`collatz_seam_carry_and_horizon_bit.py`](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/collatz_seam_carry_and_horizon_bit.py): Two's-complement parity transfer, $M(r)M(\bar{r})=3^L<4^L$, analytic $k=1,2$ exclusions, six-way equipoise collapse, Laws 9–11 (`+27/-5` fault; `3x+q` falsifiers), 47-odd-run floor, and conditional cycle bounds ($L \le 17{,}087{,}914$ pos; $L \le 10{,}444{,}046$ neg; global closure above $\lvert x\rvert \le 2^{40}$ open).
- [`prime_constants_lenses_and_ideal_splitting.py`](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/prime_constants_lenses_and_ideal_splitting.py): Dedekind–Kummer `PrimeIdeal` splitting, Dedekind's 1878 essential index divisor $p=2$, cyclotomic valuations $v_p(\Phi_n(b))$, top-prime peeling of Euler's reciprocal mass, unit-order census $T(n,k)$, and Cornacchia $169x^2+9y^2=p$.
- [`dirichlet_greens_carry_and_schur_memory.py`](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/dirichlet_greens_carry_and_schur_memory.py): Cyclic carry-shift square $C(s)^2 = \frac{s}{2}T(s)$ with universal unit-trace inverse $\mathrm{tr}(T_+(s)^{-1}) = 1$, sparse Möbius quotient inverse, dynamic Schur crossing-trap unblinding, and Petersen `1+5+4` projectors.
- [`sensor_calibration_permutation_tomography.py`](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/sensor_calibration_permutation_tomography.py): Closed-form $(H_r H_r^\top)^{-1}$ calibration (`30` $\mathbb{F}_2$ kernels vs. `840` rational projectors), `420`-state noncommutative Pasch scheme, blind-tread base shear, and `77/140/168` conservation arbitrage (`792/1,232` uniform).
- [`spectral_deconvolution_and_secded_stream.py`](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/spectral_deconvolution_and_secded_stream.py): String-rotation finite field $\mathcal{F}_{b,p} \cong \mathbb{F}_p$, odd-prime character law $\chi(ab^j)=\chi(a)(-1)^{Hj}$ across co-equal `[7,4,3]` Fano planes (`42 = 21+21`), composite kernel $K_N$, and Midy `280/f` rank restoration.
- [`presentation_deck_hamming_instrument.py`](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/presentation_deck_hamming_instrument.py): Exact `16 x 8` `[7,4,3]` periodic tiling over all `128` words, `0x7F` `16 -> 8` basin fold, carry-XOR bridge (`256/256` linear XOR vs. `88/256` nonlinear AND closure), and Fano delimiter line `[ , ]`.
- [`relational_schema_repair_and_polarized_horn.py`](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/relational_schema_repair_and_polarized_horn.py): Dual cocircuit obstruction census, zero-hallucination complement-polarized Horn closure (`28/36 -> 0` false parity words), lossless-join split-view repair, and `16/16` Berkson minors.
- [`projective_mobius_tropical_and_cyclic_fixpoint.py`](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/projective_mobius_tropical_and_cyclic_fixpoint.py): Three-trial $\mathrm{PGL}_2(\mathbb{Q})$ Möbius inversion, pivoted Werner–Thiele continued fractions, tropical $(\min,+)$ crease root solver, and schedule-confluent Knaster–Tarski fixpoints.
- [`non_von_neumann_epoch_and_untime_control.py`](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/non_von_neumann_epoch_and_untime_control.py): Stateless `1.000x` `[8,4,4]` `EpochInverse` stream codec ($O(1)$ 2-byte seek), table-free $\mathrm{GF}(8)^2\times\mathrm{GF}(2)$ trace ALU, and `15/15` codeword slip rescue.
- [`lossless_bf16_weight_compression.py`](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/lossless_bf16_weight_compression.py): Fixed-stride `.rxp13` row winding (`13.125` bpw), headerless Fano-Octave `[8,4,4]` packing (`11.36` bpw on synthetic weights vs. `11.98` `lzma`), and 8-bit `pext`/`pdep` pair packing.
- [`multiply_free_quantized_matmul.py`](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/multiply_free_quantized_matmul.py): Associative bitplane `popcount` dot products (`0.0` permutation drift), carry-save remainder recovery on `(1, 1, 2^-41)`, and 4-bit SwiGLU routing-sketch reuse.
- [`rope_way_extrapolation_and_barycentric_kv.py`](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/rope_way_extrapolation_and_barycentric_kv.py): Flip-reverse `WAY`-bit `RoPE` folding (`0` wall jumps to `131,072` tokens), Bayes-reverse head ownership $Q_{h,s}$ from softmax LSE scalars, and `ResCarry` KV eviction.
- [Rectangular shrinkage](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/spiked_casorati_svd_and_fd_epoch_sieve.py) compares both regression directions on synthetic 36 × 12 patches and separately checks the 512 × 48 edge ratio and framewise displacement.
- [`nonabelian_gauge_holonomy_and_cographic_faults.py`](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/nonabelian_gauge_holonomy_and_cographic_faults.py): Rational Hodge–Helmholtz split, Stoer–Wagner cographic cut-distance sparse fault repair (`0` $L^2$ smearing), and rational Cayley $\mathrm{SO}(3,\mathbb{Q})$ loop holonomy.
- [`relativistic_ephemeris_and_lensing_tomography.py`](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/relativistic_ephemeris_and_lensing_tomography.py): Voyager 1 `16.022 h` one-light-day endpoint split, $(\partial_\omega - \omega^{-1})$ GR/magnetized-plasma separation, two-plane lens Jacobian curl $b[U_2, U_1]$, and algebraic Tolman–Klein inversion.
- [`boson_fermion_stabilizer_and_symplectic_pauli.py`](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/boson_fermion_stabilizer_and_symplectic_pauli.py): Order-6 symplectic 4-qubit `256 = 136 + 120` Pauli split, infinite-Fock Bose–Fermi syndrome equivalence, homodyne port-sum gain calibration, and Extended Binary Golay `[24,12,8]`.
- [`integer_lattice_torsion_solver.py`](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/integer_lattice_torsion_solver.py): Five-class unimodular and Bockstein $p$-torsion solver ($\lvert\det L_{\mathrm{Fano}}\rvert = 24$), Composed Ambiguity Boundary, $16\times 16$ unimodular inverse, and singular $N=6k$ overlap inverse.
- [`coalescing_nodes_divided_differences.py`](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/coalescing_nodes_divided_differences.py): Confluent Cauchy–Jacobi rational pole recovery at coalescing nodes (`0` error), `{0,1}` cyclotomic divided-difference classifier, and censored Beta-moment inversion.
- [`unicode_math_homograph_sanitizer.py`](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/unicode_math_homograph_sanitizer.py): Lossless UTF-8 homograph separation (`P` vs. `Π` + PEP-3131 AST), unique cyclic-equivariant `[7,4,3]` section $q_{\mathrm{sec}}$, `ISO 80000-2` SI case-space disambiguation, and 4-lane `LingCode` parser.
- [`hydrogen_embedded_lens_eversion.py`](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/hydrogen_embedded_lens_eversion.py): Opposite-pole $\mathrm{PGL}_2$ QED/QCD lenses, `S(3,4,8)` hydrogen eversion, `SO(10)` 16-plet & anomaly lock (`w = 3/8`), Nielsen vacuum magnetic lensing (`-12:1`), 2-loop `SYM/NONSYM/ASYM` metric flip, coupled Higgs/threshold/`N_g` scene, exact `D_tri` / `det[H_u, H_d]` / Georgi–Jarlskog / GST / $\nu^c$ seesaw relations, and 5-class `{SYM, ASYM, NONSYM, NONE, UNSYM}` differential tessellation.
- [`projection_artifact_spectroscopy.py`](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/projection_artifact_spectroscopy.py): Reversible $(\Sigma, \Delta)$ dual-channel readout, $\mathbb{Z}/6\mathbb{Z}$ DFT mutually unbiased duality, Midy/Bézout restoration (`4 -> 6`), dual Fano Betti `(1,8,0)`, cold-plasma separator $H_\omega$, carry-cascade thresholds, Sylow-2 trichotomy, and bare-`137` CODATA separation.

---

## Related studies and software

| Study or package | Scope |
| :--- | :--- |
| [`dossiers`](https://github.com/TheCosmicPattern/dossiers) | **The Residual Dossiers** — `cosmic_pattern` library, `21` standalone demonstrators (`demonstrators/`), `10` reference benchmarks (`benchmarks/`), MATLAB/Octave fMRI BBP drop-in, zero-setup notebooks, and `139`-role reference handbook across 8 topic fields. |
| [axioms](https://github.com/TheCosmicPattern/axioms) | First-principles symmetric $K_6$ relational axioms, reversible terminology topology, and zero-float `pure_relations` verification package. |
| [`the-cosmic-pattern`](../../the-cosmic-pattern/README.md) | Gateway overview, bit-level walkthroughs, and twelve parameter-free continuum verifiers. |
| [`complement-and-carry`](../../complement-and-carry/README.md) | Focused monograph and verifier on $\sim z = -1 - z$, Zero-Mass Couple, all-splits seam carries, Laws 9–11, and conditional cycle bounds. |
| [`ascii-hamming-silicon`](../../ascii-hamming-silicon/README.md) | Focused reference and verifier on `0x7F` mirrors, co-equal `[7,4,3]` / `[8,4,4]` parity sections, `16 x 8` periodic tiling, $S_7$ projector splits, and 0-multiply $\mathrm{GF}(2^3)$ kernels. |

The [account profile](https://github.com/TheCosmicPattern/TheCosmicPattern) connects these studies with [Collatz](https://github.com/TheCosmicPattern/collatz), [Relational Distinction](https://github.com/TheCosmicPattern/relational-distinction) and [Kernels](https://github.com/TheCosmicPattern/kernels).

---

## Verification, Scope Discipline & License

- **Zero external dependencies**: Runs under standard-library CPython `3.9` through `3.15+`.
- **Synthetic vs. empirical scope**: ML and fMRI benchmarks evaluate deterministic synthetic test benches; raw clinical DICOMs and production LLM checkpoints are out of scope.
- **Proved identities vs. open problems**: Finite-length algebraic laws and conditional $\lvert x\rvert \le 2^{40}$ certificates are separated explicitly from open asymptotic conjectures.
- **License**: [Apache-2.0](https://github.com/TheCosmicPattern/dossiers/blob/main/LICENSE) with Section 3 patent grant and public prior-art [`NOTICE`](https://github.com/TheCosmicPattern/dossiers/blob/main/NOTICE).
