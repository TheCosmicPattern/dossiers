# Scientific Phase Portraits & Visual Plates (`assets/`)

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Bit-by-Bit Guide](../BIT_BY_BIT_GUIDE.md)** · **[Methods](../METHODS.md)**
<!-- COSMIC-NAV-TOP -->

Deterministic, zero-JavaScript vector phase portraits and geometric plates rendered natively by GitHub Markdown and computed directly from exact Python mathematics in [`../methodologies/generate_visual_assets.py`](../methodologies/generate_visual_assets.py):

---

## 1. [`cosmic_pattern_hero.svg`](cosmic_pattern_hero.svg) — Four-Quadrant Mathematical Phase Plate

![The Cosmic Pattern — Exact Phase Portraits](cosmic_pattern_hero.svg)

- **Quadrant I (All-Splits Seam-Carry Phase Portrait)**: Plots exact normalized interior-cut coordinates $\bigl((\Delta_a + \Delta_b)/2^m,\; (\mu_a\eta + \mu_b\xi)/2^m\bigr)$ across first crossings $\Delta_r = \Delta_a + \Delta_b + \mu_a\eta + \mu_b\xi$. Every point lies strictly above the $\Delta_r = 0$ diagonal (`0` violations); across `11,098` cuts for $3 \le m \le 16$, `2,115` cuts satisfy $\Delta_a \le 0 \wedge \Delta_b \le 0$ (amber points inside the shaded upper-left wedge) and land in $\Delta_r \ge 1$ solely via the suffix quotient carry $\mu_b\xi = (2^{m-j} - 3^{k-k_a})\lfloor v_r / 3^{k-k_a}\rfloor$ (`96.42%` dominance).
- **Quadrant II (Complete Dual Projective Fano Twin `PG(2,2)`)**: Draws both co-equal 7-point, 7-line cyclic Hamming `[7,4,3]` planes (`6` straight projective lines + `1` inscribed circle per plane): `Plane A` ($g_A(x) = x^3 + x + 1$, cyclic shifts of $\{1, 2, 4\}$) and reciprocal `Plane B` ($g_B(x) = x^3 + x^2 + 1$, cyclic shifts of $\{3, 5, 6\}$). Their intersection is $\{0, 127\}$; dyadic bases $b = 2^k$ have $\chi_7(b) = +1$ and preserve each plane separately, whereas decimal $b = 10 \equiv 3 \pmod 7$ has $\chi_7(10) = -1$ and exchanges $A \leftrightarrow B$ at every digit step (`42 = 21 + 21` affine split).
- **Quadrant III (rotary positions).** The dashed curve wraps from 2047 to 0. The solid curve folds at the boundary, so positions 2047 and 2048 both have folded index 2047. They are one token apart. Positions 0 and 4096 even share the same folded index and orientation. For window number $k$, width $L$ and folded index $f$, the original position is $(-1)^k f+kL+(k\bmod 2)(L-1)$. The window translation cancels when comparing positions in the same window and supplies the missing separation across windows. [Executable displacement calculation](../demonstrators/rope_way_extrapolation_and_barycentric_kv.py).
- **Quadrant IV (Rectangular `512 x 48` Marchenko–Pastur Spectrum & BBP Curves)**: Plots the noise singular-value bulk density $\rho_{\mathrm{MP}}(y)$ on $[\lambda_-, \lambda_+]$ ($r_{\mathrm{MP}} = \frac{\sqrt{512}-\sqrt{48}}{\sqrt{512}+\sqrt{48}} = \frac{35 - 8\sqrt{6}}{29} \approx 0.5312$) together with four analytical singular-value maps above $\lambda_+$: hard cutoff $y\cdot\mathbf{1}_{y \ge \lambda_+}$, true BBP spike root $\theta_{\mathrm{spike}}(y)$, square-assumed shrinkage $\sqrt{y^2 - \lambda_+^2}$ ($\lambda_- = 0$), and exact rectangular Frobenius-optimal shrinkage $\eta_{\mathrm{GD}}(y) = \theta_{\mathrm{spike}}(y)\,c_U(y)\,c_V(y) = y^{-1}\sqrt{(y^2-\lambda_+^2)(y^2-\lambda_-^2)}$.

---

## 2. [`benchmark_dominance_and_phase.svg`](benchmark_dominance_and_phase.svg) — Quantitative Benchmark Plate

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="benchmark_dominance_and_phase.svg">
  <img alt="Weight compression, a three-frame exclusion and two surveys. The same extra rise settles only the first survey. Complete readings follow." src="benchmark_dominance_and_phase_light.svg" width="100%">
</picture>

- **Panel A (`BM-01` Lossless BF16 Neural Weights)**: Compares raw 16-bit `bfloat16` (`16.00` bpw), `.rxp13` $O(1)$-row winding (`13.125` bpw), `zlib -9` (`12.80` bpw), `bz2 -9` (`12.28` bpw), `lzma` (`11.98` bpw), and headerless 3-bit Fano-Octave `[8,4,4]` (`11.36` bpw, `0` entropy coder, `0` bit errors).
- **Panel B (BM-04).** Every drifting frame is below 0.20 mm, yet none belongs to a calm epoch. In the second trace, frame 30 is the only spike. The epoch containing it spans frames 30–32. The other 57 frames pass the raw epoch criteria of mean below 0.05 mm and maximum below 0.10 mm. The curves and shaded interval use the [benchmark inputs and segmentation](../demonstrators/spiked_casorati_svd_and_fd_epoch_sieve.py).

### Which line would you remeasure?

**Panel C (BM-05).** Site 0 is at height zero. Read 13 as the rise from site 1 to site 3, the height at 3 minus the height at 1. Exactly one report is wrong, by an unknown amount in either direction. In order 01, 13, 02, 23, 12 the original reports are **3, 7, 7, 8, 4**. The two routes to site 3 give 10 and 15. Least squares gives the heights $(0,29/8,51/8,25/2)$, changing all five rises. Can you make just one correction?

The triangle through 0, 1 and 2 closes because $3+4=7$. A single error on it would break that equality. So both intermediate heights are right and only 13 or 23 can be wrong. Each dashed line in the figure shows one possible correction. Now try the changed reports **8, 7, 7, 3, 4**. This time the triangle through 1, 2 and 3 closes. Its three heights can shift together.

| Survey | Change one rise | Heights at sites 0, 1, 2, 3 | Predicted rise from 1 to 3 |
|---|---|---|---|
| Original | 23 to 3 | 0, 3, 7, 10 | 7 |
| Original | 13 to 12 | 0, 3, 7, 15 | 12 |
| Changed | 01 to 3 | 0, 3, 7, 10 | 7 |
| Changed | 02 to 12 | 0, 8, 12, 15 | 7 |

**Keep each row together.** Picking 3 at site 1 and 12 at site 2 would give a rise of 9 across the middle. Every repair gives 4. Even before finding the heights, the three edge-disjoint routes from 1 to 2 give $4,-1,4$ in the original and $-1,4,4$ in the changed survey. At least two routes must be right.

An independent, exact rise of 7 on 13 selects height 10 in the original and leaves both rows in the changed survey. A reading of 12 selects 15 in the original and contradicts both changed rows. For the changed survey measure 01 or 02 instead. In either survey the distinguishing predictions differ by 5, so equal absolute error bounds below $5/2$ keep them apart. At $5/2$ the midpoint fits both.

What if you must book the line in advance, or reuse an instrument with a bias? [Try the reverse direction](../benchmarks/README.md#which-way-should-the-surveyor-go) · [Run the diamond calculation](../demonstrators/nonabelian_gauge_holonomy_and_cographic_faults.py) · [How the drawings are checked](../tests/README.md#what-remains-certain-when-the-source-is-ambiguous)

---

## 3. [`bidirectional_architecture.svg`](bidirectional_architecture.svg) — Commutative Verification Cycle

![Bidirectional Information Flow](bidirectional_architecture.svg)

Shows the four-stage forward generation and reverse invariant audit loop verified by [`../methodologies/cleanroom_and_sync_gate.py`](../methodologies/cleanroom_and_sync_gate.py).

```bash
python3 -B -W error methodologies/generate_visual_assets.py
python3 -B -W error methodologies/generate_visual_assets.py --check
```

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Bit-by-Bit Guide](../BIT_BY_BIT_GUIDE.md)** · **[Continuum Pillars](../CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md)**
<!-- COSMIC-NAV-BOTTOM -->
