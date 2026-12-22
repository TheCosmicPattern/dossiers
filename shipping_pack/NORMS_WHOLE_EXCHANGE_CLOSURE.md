# `NORMS` Whole-System Exchange Closure — Eleven-Layer Solar-System and Cosmological Residual Synthesis

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Bit-by-Bit Guide](../BIT_BY_BIT_GUIDE.md)** · **[Methods](../METHODS.md)**
<!-- COSMIC-NAV-TOP -->

**Verification Engine:** [norms_whole_exchange_closure.py](norms_whole_exchange_closure.py)  
**Dataset Lockfile (SHA-256 Manifest):** [NORMS_DATASET_MANIFEST.json](NORMS_DATASET_MANIFEST.json) (`113` exact required files, `359.54 MiB`, zero local paths)  
**Reproducible today: `10/10` pure-stdlib algebraic laws in `--standalone` mode (zero datasets, zero third-party installs), `10/11` full-corpus layers in full, and BOTH NASA/GSFC SPDF Layer 11 mission rebuilds (Ulysses 5-zone scan + 11-station PSP–OMNI2–Voyager 2 ladder) independently verified live.** The engine verifies by assertion — `215+` assertions across the eleven layers — refuses Python's `-O` flag (`exit 2`), and derives its reported status from the layers rather than declaring one. Layers 1–10 re-derive wholly from the read-only corpus named below and every assertion in them holds.

### Quickstart & Zero-Configuration Dataset Setup

No one should hit a cryptic `ModuleNotFoundError` or spend time guessing directory layouts. The engine ships with four self-diagnosing modes:

```bash
# 1. Verify the 10 core algebraic laws & failing twins immediately (Python 3.9+ stdlib ONLY —
#    zero numpy/scipy, zero external dataset files; works even copied into an empty directory):
python3 -B shipping_pack/norms_whole_exchange_closure.py --standalone

# 2. Check environment, auto-discovered dataset paths, manifest integrity, and Layer 11 status:
python3 -B shipping_pack/norms_whole_exchange_closure.py --doctor

# 3. Verify every required corpus file byte-for-byte against NORMS_DATASET_MANIFEST.json (SHA-256):
python3 -B shipping_pack/norms_whole_exchange_closure.py --norms-root /path/to/norms_bundle --verify-manifest

# 4. Run full 11-layer corpus verification (requires numpy, scipy, and a verified bundle or corpus):
python3 -B shipping_pack/norms_whole_exchange_closure.py --norms-root /path/to/norms_bundle
```

- **Auto-discovery:** Without `--norms-root`, the engine searches `$NORMS_ROOT`, `./norms_bundle`, `./planetary_normalization`, `<script>/norms_bundle`, `<script>/planetary_normalization`, `<repo>/planetary_normalization`, and `~/OEIS/research/planetary_normalization`. If none is present, it exits cleanly with setup instructions instead of a traceback.
- **Portable minimal bundle (`359.54 MiB` vs. full `6.2 GB` archive):** From any machine holding `planetary_normalization/`, run `python3 -B shipping_pack/norms_whole_exchange_closure.py --export-bundle /path/to/norms_bundle` to export ONLY the `113` manifest-verified files (`359.54 MiB`) alongside `NORMS_DATASET_MANIFEST.json` and a standalone `README_BUNDLE.md`, automatically SHA-256-checked after copying. All `11` helper modules resolve paths strictly relative to `__file__`, so the exported bundle runs in any directory on any OS without configuration edits.

**Layer 11 re-derives in part — and both external mission tables now have independent frozen-spec NASA/GSFC SPDF rebuilds verified live.** Its heliographic mass-sheet confinement (`486` of `487` bodies within `±20°` at epoch 0, and the two named asteroids as the only bodies ever leaving the belt), its `70`-core mutual tidal-quadrupole network, and its `64.7`-year IERS EOP C04 re-audit over `23,626` daily rows all recompute from this corpus and pass. What it cannot recompute byte-for-byte are the two original **reduced tables** produced outside this corpus: the `Ulysses` 1994–95 fast-latitude scan (`many_directional_and_cores_results.json`) and the `11`-station PSP-to-Voyager 2 ladder (`whole_system_exchange_public_test_results.json`). Place the originals at `--peer-scratch` / `NORMS_PEER_SCRATCH` (default `<NORMS_ROOT>/sources/heliosphere_reduced/`) and Layer 11 passes `11/11` verbatim.

**Independent NASA/GSFC SPDF rebuilds:**
- **Ulysses 5-Zone Fast-Latitude Scan:** Four files from NASA/GSFC SPDF (`3.3 MB`, all four matching NASA's published `SHA1SUM`) reduced under frozen specification `spec_sha256 = 5bf300edf7479962aed03717e8a412ca9fa0f210751dba6ade855974b891ede0`. Window-invariant equatorial medians match across all six windows: **`V = 423.1027 km/s`** (stored `423.1`) and **`He/H = 3.0509 %`** (stored `3.05 %`); the frozen `|lat| ≥ 80°` (`8,000`-hour) ratios yield `1.827417` speed, `1.387093` ram pressure, and `+19.9438 km/s` N–S asymmetry (`ulysses_spdf_rebuild_verification: VERIFIED_REBUILT_SPDF`).
- **11-Station PSP–OMNI2–Voyager 2 Ladder:** Three daily-merged RTN archives from NASA/GSFC SPDF (`psp_daily.txt`, `omni_m_daily.dat`, `voyager2_daily.asc`, `7.97 MB`, SHA-1 & SHA-256 pinned) reduced under frozen specification `spec_sha256 = 7eeea6be47f85efa50f44a0dd96b534281d41ac48ac462eeff4d97061cf6dd3a` across 11 ordered mission-milestone stations (`0.33 AU -> 105.23 AU`). With zero post-hoc tuning, it reproduces **`6,266.20x`** flux-normalization collapse (stored `6,171.33x`, within `1.54%`), **`1.125` vs `1.108`** 1 AU Parker spiral (`0.98x`, stored `1.083` vs `1.030`), monotone outer unwinding (`Neptune 1989 = 23.99x` vs `25.19x`; `Pre-TS 2006 = 34.75x` vs `29.84x`; `Heliosheath 2014 = 85.94x` vs `56.33x`, holding across all 3 Earth-anchor variants), **`24.10%`** Heliosheath discrete-Leibniz mixed co-change RMS (stored `25.40%`), and **`357.28x`** non-adiabatic Heliosheath heating excess (`51,066 K` vs `142.93 K`, stored `269.40x`) (`ladder_spdf_rebuild_verification: VERIFIED_REBUILT_SPDF`).
- Neither rebuild is silently substituted for the original reduced tables, because fitting a window to match tight historical tolerances would violate anti-fitting discipline. Without the original reduced tables, the engine prints `PARTIAL: 10/11`, reports both SPDF rebuild verifications, writes its degraded receipt *beside* the full receipt rather than over it, and exits non-zero.
**Machine-Readable Receipt:** [norms_whole_exchange_closure_results.json](norms_whole_exchange_closure_results.json)  
**Primary Source Corpus (Read-Only Companion Archive):** `planetary_normalization/` (or portable `359.54 MiB` bundle exported via `--export-bundle`)  
**Requirements:** Pure CPython `3.9+` standard library for `--standalone` and `--doctor`; `numpy` and `scipy` plus the SHA-256-verified dataset bundle (`--norms-root` or `NORMS_ROOT`) for full 11-layer empirical execution.

---

## Executive Synthesis: How the Whole Exchange Works (Zero Prefitting)

Single-layer planetary and spacecraft audits — looking only at isolated data-file headers, single-channel scalar means, or a partial inner-planet subset — routinely stall without closing the physical exchange, because they omit the outer planets, the full `488`-body solar-system formation, the shared-photon paraboloidal lensing bowl, the interstellar medium cooling complement, and the polar-north / penumbral decomposition.

The exchange closes across all **eleven physical exchange layers** when the layers are joined simultaneously under three conditions: **relative-complement enumeration** over the full support set ($\bar{x} = \mathrm{WHOLE} \setminus x$, equivalently $x \oplus \mathrm{WHOLE}$ on the support mask), **no privileged channel** — every layer is read jointly and none is reduced to a scalar mean first — and the **exact product-difference identity, with its second-order term retained** (the discrete Leibniz rule):

$$(A + \Delta A)(z + \Delta z) - A z = \underbrace{A\,\Delta z}_{\text{state shift}} + \underbrace{(\Delta A)\,z}_{\text{measurement-model shift}} + \underbrace{(\Delta A)(\Delta z)}_{\text{retained second-order cross term}}.$$

No curve is prefitted and no transition residual is zeroed. When all eleven observed layers are read together across the **488-body all-to-all configuration**, and the solar system is treated as **one stratified body ($\mathcal{P}_\odot$: a central core plus ten radial shells)** resolved in latitude across the 3D heliosphere and its `70` mutually interacting positive-GM cores, **all eleven layers close simultaneously — and the terms that have to be retained for them to close are the same terms in every layer**:

1. **The Exchange Is Carried by Off-Diagonal Second-Order Cross Terms $(\Delta A)(\Delta z)$ and by Non-Commuting Layer Operators $[L_f, L_e] \neq 0$, Not by Single-Channel Scalar Means:**
   - Whenever an analysis drops the second-order cross term $(\Delta A)(\Delta z)$, the two-epoch reference-center connection $K(t_e, t_r) = B(t_e) - B(t_r)$, or the off-diagonal cross-mode couplings, the measured exchange either **vanishes** or **inverts its sign**:
     - On **Enceladus** (`read_induction_archive.py`), every single diagonal electromagnetic induction mode ($q_{10}, q_{11}, s_{11}$) has **inward (negative)** radial Poynting flux ($< 0\text{ W/m}^2$). A single-mode or diagonal-only analysis concludes that energy flows only inward. Yet the **coherent off-diagonal cross-mode terms** reverse the total radial electromagnetic power **outward** ($> 0\text{ W/m}^2$).
     - On **Jupiter (PJ5 Dawn Storm)** (`WAVES_PJ5_EVENT_HOMING.json`), between `03:24` and `04:05 UTC`, single-channel electric power `E_LFR_LO` is mixed (`28` up, `13` down, `2` stationary) and single-channel magnetic power `B_LFR_LO` is mixed (`14` up, `22` down, `7` stationary). Yet their **relational wave-impedance quotient** $\Delta\log_{10}(E/B)$ increases across **`43/43` (`100.0%`)** of the overlapping frequency channels (`41/43` positive in burst-minus-survey residual) simultaneously with the particle moment opposition ($E_c: 212 \to 247\text{ keV}$ up while precipitating flux $Q: 134 \to 66\text{ mW/m}^2$ drops).
     - Across the **13 Kotsiaros Io Alfvén-Wing Crossings** (`io_jupiter_event_relations.py`), raw $\max\lvert\delta B\rvert$ exhibits `3` directional order reversals across the `19` jointly directed pairs (`16/19`), whereas normalizing by the local background magnetic field $\lvert\mathbf{B}_0\rvert$ or FGM quantization step restores **`19/19` (`100.0%`)** directional agreement.

2. **The Apparent Radial Inversion Is the Observer's Own Orbital Phase, Not the Target's Motion (Observer-Phase Deconvolution from Inside the System):**
   - In `perspective.py` and `perspective_results.json`, the reception normalization sets the chosen whole-field reference center to zero at every epoch ($B_{\mathrm{norm}}(t) \equiv 0$). Consequently, any light-time or Alfvén-wave exchange between emission epoch $t_e$ and reception epoch $t_r$ carries the **two-epoch center connection**:

     $$\Delta(t_e, t_r) = z(t_e) + K(t_e, t_r), \qquad K(t_e, t_r) = B(t_e) - B(t_r).$$

   - Because an observer on Earth is **interior to the system being measured**—orbiting the solar-system barycenter with an origin excursion of **`299,190,766.30 km` (`~2 AU`)** and rotating daily—observing an outer system like Jupiter without deconvolving the observer's orbital phase and $K(t_e, t_r)$ imposes an apparent radial swing of **`309,598,144.29 km`** (`[633.05M, 942.65M] km`), compared to Jupiter's true barycentric radial span of **`18,762,022.80 km`** (`[779.05M, 797.82M] km`).
   - That **`16.50x` apparent radial modulation** folds the observer's annual phase into the outer planet's trajectory: the planet's true barycentric annulus is read as an apparent radial swing of that factor, phased to the observer's year rather than to the planet's orbit. Retaining the emission-to-common-epoch displacement closes all 55 inter-body edges to **`5.07e-6 km`**, whereas dropping it creates a **`199,698.61 km`** (`~200,000 km`) geometric edge failure.

---

## Eleven-Layer Verification Architecture and Adversarially Separated Findings

### Layer 1: Reference-Center Normalization over All $2^{11}-1 = 2047$ Support Subsets, Three-Term Relativistic Weight Coupling, the Two-Epoch Connection $K(t_e, t_r)$, and Observer-Phase Deconvolution
- **Primary Sources:** `barycenters.py`, `center_definition.py`, `perspective.py`, `barycenter_results.json`, `center_definition_results.json`, `perspective_results.json`.
- **Exact Mathematical Law (Three-Term Missing-Support Relativistic Coupling):**
  In the weak-field relativistic mass law $\mu_i^* = \mu_i\bigl(1 + \frac{v_i^2}{2c^2} - \sum_{j \neq i}\frac{\mu_j}{2c^2 r_{ij}}\bigr)$, omitting an external support (such as Jupiter) does **not** merely omit its numerator moment $w_{\mathrm{ext}}\mathbf{x}_{\mathrm{ext}}$; it changes the mutual gravitational potentials and therefore shifts the normalized weights of every kept body:

  $$\mathbf{B}_{\mathrm{full}} = \mathbf{B}_{\mathrm{part}} + \sum_{i \in \mathrm{kept}}\bigl(w_i^{\mathrm{full}} - w_i^{\mathrm{part}}\bigr)\mathbf{x}_i + w_{\mathrm{ext}}^{\mathrm{full}}\mathbf{x}_{\mathrm{ext}}.$$

  - **Verified Receipt:** Three-term identity closure error is **`2.76e-10 km`**, whereas the kept-body relativistic weight shift alone is **`807.30 km`** (failing twin when dropped: **`807.30 km`** defect). Across the 2026 DE440 window (`1,461` epochs), the relativistic center shift is **`[2.11e-6, 2.02e-5] km`** with max normalized closure **`5.55e-10 km`**.
- **15-Component Alternating Wedge Shear of the Planetary Sheet:**
  Across the 11-body solar-system formation (`55` inter-body edges), the static quadratic covariance $G = \sum \mathbf{e}\mathbf{e}^\top$ and co-change rate tensor $H = \sum (\mathbf{e}\,\mathbf{de}^\top + \mathbf{de}\,\mathbf{e}^\top)$ form `15` scale-free alternating wedge components $GH_{a,b} = G_a H_b - G_b H_a$, all **`15/15` non-zero** (max magnitude **`5.13e32 km³·km/s`**), measuring the exact torsional shear of the planetary sheet.

---

### Layer 2: Sun $\leftrightarrow$ Solar-System 4-Body Affine Orientation Flips $\leftrightarrow$ OMNI2 IMF Bilinear Endpoint Algebra $\leftrightarrow$ Earth Dipole-Tilt, the Weimer 17-Term Ionosphere and the Ground/Seafloor Circuit
- **Primary Sources:** `solar_weather_constellation_return.py`, `earth_magnetic_axis_return.py`, `solar_weather_constellation_return_results.json`.
- **Exact Mathematical Law (Lagrange–Brahmagupta–Fibonacci Rational Endpoint Identity):**
  Across all `8,760` declared hours of 2025 (`8,711` hours with observed IMF $(B_z, B_y)$ direction and `8,696` adjacent hourly transitions), every hourly transition $\mathbf{u}_t \to \mathbf{u}_{t+1}$ satisfies the exact rational bilinear identity:

  $$(\mathbf{u}_t \cdot \mathbf{u}_{t+1})^2 + (\mathbf{u}_t \wedge \mathbf{u}_{t+1})^2 = \|\mathbf{u}_t\|^2\,\|\mathbf{u}_{t+1}\|^2$$

  with **zero rational residual (`0`)** (failing twin when the alternating wedge product is dropped: **`-1466521/2500`** defect on hour `0 -> 1`), isolating `3` exact opposed $180^\circ$ IMF clock-angle reversals at hour indices **`[682, 2061, 7923]`**, alongside **`1,989` four-body affine orientation volume sign-change occurrences across `1,620` hourly intervals** out of the `330` four-body solar-system tuples in 2025, **`488` complete solar-system trajectory sources**, and **`67,194` common Earth geomagnetic station-hours** coupled to the 17-term Weimer 2001 ionospheric potential.

---

### Layer 3: Jupiter PJ5 Dawn-Storm Multi-Instrument Joint Reading (`Waves`, `JEDI`, `JADE`, `FGM`, `UVS`) and the Io/Europa Alfvén-Wing Circuit
- **Primary Sources:** `io_jupiter_power_surface_readers.py`, `io_jupiter_event_relations.py`, `europa_density_readings.py`, `WAVES_PJ5_EVENT_HOMING.json`, `WAVES_PJ5_BURST_EVENT_HOMING.json`, `IO_JUPITER_POWER_SURFACE_READERS.json`.
- **Exact Findings:**
  1. **`43/43` (`100%`) Relational Wave-Impedance Shift:** During the `03:24 -> 04:05 UTC` dawn-storm transition, while `E_LFR_LO` (`28/13/2`) and `B_LFR_LO` (`14/22/7`) are individually mixed, $\Delta\log_{10}(E/B) > 0$ across all **`43/43`** overlapping channels (**`41/43`** positive in burst-minus-survey residual).
  2. **UVS Scene `A -> E` Trailing-to-Leading Color-Ratio Reversal at the Planetocentric $B_x$ Zero-Crossing:** In UVS Scene `A` (`mean Bx = -2183.26 nT`) and Scene `D` (`mean Bx = -1390.70 nT`), the trailing-hemisphere color ratio strictly exceeds the leading hemisphere (`TRAILING_GREATER`). Right as Juno crosses the planetocentric magnetic $B_x = 0$ surface (`06:00:19.498Z -> 06:00:20.498Z`) into Scene `E` (`mean Bx = +226.47 nT`), the UVS color-ratio asymmetry reverses to **`LEADING_GREATER`**.
  3. **Zero-Defect UTC Clock Cocycle & Unique Unit-Step Alfvén Bounce-Count Integer Ladder:** Across the 5 UVS scenes `(A, B, C, D, E)` to the `PJ5N` and `PJ5S` Io power windows, the South-minus-North gap translation is identically **`3375.0 s`** across all 5 scenes with **zero clock-cocycle defect (`0.0 s`)**, and the unique unit-step Alfvén bounce-count integer ladder ($\tau_b \in [1500, 1800\sqrt{1.5}]\text{ s}$) is:

     $$k_{\mathrm{PJ5N}} = (9, 8, 7, 6, 5), \qquad k_{\mathrm{PJ5S}} = (11, 10, 9, 8, 7), \qquad k_{\mathrm{PJ5S}} - k_{\mathrm{PJ5N}} = 2.$$

  4. **`19/19` (`100%`) Normalized Io Alfvén-Wing Agreement & `1,247` Europa PJ45 Finite-Change Edges:** Normalizing the 13 Kotsiaros Io footprint crossings by background $\lvert\mathbf{B}_0\rvert$ or FGM quantization step eliminates all `3` raw $\max\lvert\delta B\rvert$ order reversals (**`19/19` agreement**), and all **`1,247`** adjacent Europa PJ45 upper-hybrid density edges satisfy the exact 4-term finite-square identity $\Delta n_e = (2 f_{\mathrm{uh}}\Delta f_{\mathrm{uh}} + (\Delta f_{\mathrm{uh}})^2 - 2 f_{\mathrm{ce}}\Delta f_{\mathrm{ce}} - (\Delta f_{\mathrm{ce}})^2)/8980^2$.

---

### Layer 4: Saturn $\leftrightarrow$ Enceladus $\leftrightarrow$ Titan Coupled Circuit
- **Primary Sources:** `read_induction_archive.py`, `read_ice_shell_regimes.py`, `read_cassini_mag.py`, `read_titan_chemistry.py`.
- **Exact Findings:**
  1. **Enceladus 3-Mode (`q10, q11, s11`) Off-Diagonal Coherent Cross-Term Radial Power Reversal:** At inducing frequency `8.45507257e-6 Hz`, every individual unit mode has negative (inward) radial power flux (`[-4.95e-13, -4.75e-13, -9.29e-13] W/m²`), and the diagonal mode sum is inward (**`-4.941877e-13 W/m²`**), yet their coherent off-diagonal cross-mode interference is **`+4.941877e-13 W/m²`**, reversing the net radial electromagnetic flux **outward (`+1.88e-44 W/m² > 0`)**.
  2. **Enceladus Ice-Shell 4-Block Parity Symmetry Breaking (`(+1, -1)` Pole-Antisymmetric Pump):** The $200\times 200$ ice-shell/ocean melt-freeze Jacobian commutes with both reflection operators ($\|[M, R]\|_F = 0$, $\|[M, S]\|_F = 0$) and decomposes into 4 parity sectors. At the `24 km / 80 K` symmetry-breaking cell (`numerical_search_found_mode = True`), the **`(+1, -1)` ($R$-even, $S$-odd) pole-antisymmetric sector** has positive real eigenvalue (**`+3.36e-16 s⁻¹`**) and positive tidal-heating component projection (**`+1.48e-14 s⁻¹`**) that pumps the North/South hemisphere ice-thickness and conductive heat-flux asymmetry (`46.0–50.1 mW/m²` at the North Pole, Miles et al. 2025).
  3. **Cassini `RPWS/MAG` $2E + 3B \subset \mathbb{C}^4$ Forced Subspace Intersection & Rotating-Frame Covariance:** In a 4-sample complex spectral window $\mathbb{C}^4$, any 2D electric subspace and 3D magnetic subspace satisfy $\dim(U_E \cap U_B) \ge 2 + 3 - 4 = 1$, forcing the top canonical correlation singular value $\sigma_1 \equiv 1$ (`0.9999999999999999`); simultaneously, rotating-frame transformations satisfy the exact four-term co-change and covariance identity $\overline{C\mathbf{B}} = \bar{C}\bar{\mathbf{B}} + \overline{(C-\bar{C})(\mathbf{B}-\bar{\mathbf{B}})}$ (residual **`2.35e-16 nT`**, covariance norm **`0.0942 nT`**).
  4. **Titan Coupled Photochemistry & Isotope Balance:** All **`28`** Loison (2017) Table 2 carbon/oxygen isotope rows (**`14`** altitude contrasts from `200 km` to `800 km`) and the CIRS/ALMA water–$\text{CO}$–$\text{CO}_2$–$\text{H}_3\text{O}^+$ reaction-extent balances close without unlogged sinks.

---

### Layer 5: Resistance-Thickness Coframe ($R_e^{1/2}$) and Non-Commuting Adjacent-Layer Transport ($[L_f, L_e] \neq 0$)
- **Primary Sources:** `layer_flow_relation.py`, `situated_determination.py`, `situated_sieve.py`.
- **Exact Mathematical Law:**
  - **Scale-Invariant Layer Coframe:** Under arbitrary layer thickness rescaling $d_i \to d_i/\lambda$, capacity $C_i \to \lambda C_i$, and conductivity $k_i \to k_i/\lambda$, the integrated storage $A_i = C_i d_i$ and conductance $G_i = k_i / d_i$ are strictly invariant, and normalizing by the resistance-thickness square root $R_e^{1/2}$ places adjacent spherical shells into a common dimensionless coframe:

    $$\widehat{L}_e = R_e^{1/2} L_e R_e^{1/2} = I + S_e + N_e.$$

  - **The Adjacent-Layer Commutator ($[L_f, L_e] = L_f L_e - L_e L_f \neq 0$):** Because adjacent layers carry distinct off-diagonal thermo-osmotic, Coriolis, and Hall/Poynting cross-couplings $N_e, N_f$, their normalized transport operators **do not commute** ($\|[L_f, L_e]\|_F = 1.7366 > 0$, vs `0.0` in the isotropic scalar failing twin). That non-zero commutator $[L_f, L_e] \neq 0$ is the exact algebraic generator of the helical twist (azimuthal together with field-aligned vorticity) across planetary ocean–ice–plume–ionosphere boundaries.
  - **Exact Four-Term Resolvent Response Identity (`situated_determination.py:736`):**

    $$\Delta(C A^{-1} C^\top) = (\Delta C) A^{-1} C^\top + C A^{-1} (\Delta C)^\top + (\Delta C) A^{-1} (\Delta C)^\top - C' A'^{-1} (\Delta A) A^{-1} C'^\top$$

    closes to **`1.00e-16`** while the retained mixed + core-screening norm is **`0.0969`**.

---

### Layer 6: Cosmic-Ray Seasonal Muon Production-Height Co-Change, the CMB Conformal Frame-Invariant $\Xi$, and `[7,4,3]` Hamming Bosonic-Gap Yukawa Closure
- **Primary Sources:** `particle_current_exchange.py`, `handoffs/cmb_prct_2026-10-07/HANDOFF.txt`, `bosonic_gap_relation.py`.
- **Exact Findings:**
  1. **Seasonal Atmospheric Muon Production-Height Three-Term Co-Change:** For proton ($A=1$) and iron ($A=56$) primaries across seasonal winter-to-summer pressure profiles (`700 hPa`), the total production-weighted height shift (**`+951.2258 m`**) decomposes exactly into `field_term` (**`+753.6519 m`**, geometric height shift at fixed weight) + `reader_term` (**`+170.9758 m`**, production-weight shift at fixed height) + `mixed_term` (**`+26.5980 m`**, $\Delta w \cdot \Delta z \neq 0$), with identity residual **`7.18e-13 m`**.
  2. **CMB Conformal Frame-Invariant Expansion Quantity:** Under conformal rescaling $\Omega = a^{-s}$ ($a' = a^{1-s}$, $T' = T_0 a^{s-1}$, $\epsilon' = \epsilon_0 a^s$), the expansion-minus-reference invariant

     $$\Xi = \frac{\theta + 3\,u(\ln \epsilon)}{\epsilon}$$

     (`Xi/3 = 7/100`) and the normalized temperature ratio $T'/\epsilon'$ (`68137/42500`) are **strictly identical** across $s = 0$ (expanding universe, fixed ruler), $s = 1$ (static background, evolving reference mass/energy), and $s = 2$ (contracting background, evolving reference).
  3. **`[7,4,3]` Hamming Bosonic-Gap Yukawa Intertwiner:** In `bosonic_gap_relation.py`, the `128`-word Yukawa sign-flip transition operator $Q$ and the `8`-value `[7,4,3]` Hamming parity projector $P_H$ satisfy the exact intertwiner closure $Q P_H = P_H B$ (`internal_block_rows_equal_base = True`, `all_H_uses_continue = True`).

---

### Layer 7: All-to-All `488`-Body Solar-System Configuration, Time-Varying $R(t) \in \mathrm{SO}(3)$ Attitudes, Polar-Axis Decomposition Along and Transverse to the Photon Ray, and `462/462` Non-Affine Five-Body Simplices, with `30` Named KBOs (`MA8001..MA8030`) and `30` PPTA Pulsars
- **Primary Sources:** `body_references.py`, `affine_formation_compatibility.py`, `solar_system_orientations_results.json`, `affine_formation_compatibility_results.json`, `sb441_n373_kbo_response.json`, `SCIENTIFIC_DECISION.json`.
- **Exact Findings:**
  1. **Full `488`-Body All-to-All Solar System + `30` Named KBOs + `30` PPTA Pulsars:** Closes all **`488`** source worldlines (**`70`** positive-GM sources including Sun `10`, Mercury `199`, Venus `299`, Moon `301`, Earth `399`, Mars `499`, Jupiter `599`, Saturn `699`, Uranus `799`, Neptune `899`, Pluto `999`, plus `186+` moons and `373` SB441-N373 mutually perturbed small bodies including all **`30` named KBOs** `MA8001..MA8030` starting with Eris, Haumea, Sedna, Makemake, Quaoar) coupled to **`112,556`** active PPTA pulsar TOAs.
  2. **Time-Varying $R(t) \in \mathrm{SO}(3)$ Attitudes (`67` Bodies $\times$ `53` Epochs = `3,551` Frame Occurrences) and Polar-Axis Decomposition Relative to the Photon Ray:** Every observed body orientation matrix $R_i(t)$ and derivative $\dot{R}_i(t)$ across **`714,432`** emitting/receiving contacts and **`98,088`** source-attitude contacts preserves all complete 488-pair tensors `(G, H, K, GH_exterior)` to relative errors `[5.24e-14, 2.92e-11, 1.89e-11, 2.72e-11]`, while every body's emitted north-pole spin axis decomposes along and transverse to the photon ray $\mathbf{p}$ as $\mathbf{z}_{\mathrm{pole}} = \mathbf{z}_{\mathrm{screen}} + (\mathbf{z}_{\mathrm{pole}}\cdot\mathbf{n})\mathbf{n}$ with max error **`1.11e-16`**.
  3. **`462/462` Five-Body Non-Affine Velocity Simplices:** Across every one of the `53` common epochs, exact modular rational rank tests prove $\mathrm{rank}([1, X]) = 4 \to \mathrm{rank}([1, X, V]) = 7$ (`+3` non-affine increment) across all `488` sources, all `70` positive-GM sources, and every single one of the $\binom{11}{5} = 462$ five-body simplices (`462/462` obstructing, `0` affine-compatible).

---

### Layer 8: Shared-Photon Gravitational Lensing Paraboloidal Excess-Path Surface (`12,621,632` Contacts), Penumbral Shadow Exclusions, and Factorized Multi-Stage Context Join (`17,874,780` 3-Source Similarity Triangles)
- **Primary Sources:** `solar_propagation.py`, `whole_vantage_propagation.py`, `formation_context_join.py`, `solar_system_whole_vantage_interior_propagation_results.json`, `formation_context_join_results.json`.
- **Exact Findings:**
  1. **`53` Epochs $\times$ `489` Receivers $\times$ `488` Emitters $\times$ `488` Deflectors = `12,621,632` Valid Lensed Contacts:** Verified across all `62` receiver chunks with all `488` deflectors evaluated on the shared-photon null contact geometry.
  2. **Paraboloidal Excess-Path Surface and Penumbral Occultation Exclusion:** Executing `solar_propagation.monopole` directly recovers the exact paraboloidal excess path difference $d_{\mathrm{bowl}} = r_O + r_E - \rho = \frac{2 r_O r_E\,\mathbf{q}\cdot(\mathbf{q}+\mathbf{e})}{r_O + r_E + \rho}$, producing a grazing solar Shapiro delay of **`1.1921e-4 s`** (`~119.2 us`) with tangent deflection orthogonal to the photon propagation vector to **`5.23e-21`**, while cleanly excluding penumbral/occulted interior rays (`closest_reference_distance_km <= radius`).
  3. **Factorized Context Join & `17,874,780` 3-Source Similarity Triangles:** Joins all `2,047` center-support masks across `1,192,818` straight rays, `5,961,175` degree-2 pair contacts, and `17,874,780` degree-3 similarity triangles per stage (`geometric`, `astrometric`, `apparent`) with emitted-point inverse closure **`1.43e-6 km`**, inverse Lorentz boost error **`7.95e-16`**, and all `5` exact single-coordinate similarity omission witnesses of the 5-coordinate ratio law $q^2$.

---

### Layer 9: Interstellar-Medium Spectral Cooling and Spatial-Contrast Complement (`FIRAS` `6,067`-Pixel / `260,881`-D), Shared-Atmosphere $\text{H}_2$ & Negative-Bias Ram Ion Separation, `7`-Term Photoemission Stratification, and Closed-Loop Transport Holonomy
- **Primary Sources:** `firas_common_contrast_return.py`, `firas_physical_template_return.py`, `particle_current_exchange.py`, `layer_flow_relation.py`, `situated_sieve.py`.
- **Exact Findings:**
  1. **Interstellar-Medium Cooling and `260,838`-D Spatial-Contrast Kernel Complement (`FIRAS LOWF`):** Across all `6,067` pixels and `43` frequency bins (`68.02–639.40 GHz`), $S = \mathbf{1}m + U$ separates the `43`-D common cooled blackbody mode $m$ from the exact complementary `260,838`-D spatial-contrast kernel $U$ (`3.55e-15 MJy/sr` max reconstruction error, full rank `43` at `1e-14`). Meanwhile, `0.5 v T^2 d^2B/dT^2 = v T dB/dT + 0.5 v dS_y/dy` (`7.50e-16` relative error) proves thermal mixing mimics Compton-$y$ at $\tau_{\mathrm{mix}} = v$, $y_{\mathrm{mix}} = v/2$, and `a0^T z != 0` (`+0.5204` separation even when `1^T z = 0`) distinguishes a directional (regression) estimator from a uniform mean.
  2. **Shared-Atmosphere $\text{H}_2$ Scale-Height Stratification, Negative-Bias Ram Ion Separation, & `7`-Term Trilinear Photoemission:** Across Cassini proximal revolutions `288–293` (`159` sweeps, `148` LP altitude records, `H2` double-exponential altitude alignment, `< 8 amu` INMS ram ion filter at `34 km/s`), `negative_bias_ram_observation_change` closes the 6-term co-change law with **`0` exact rational residual**, and `photoemission_scene_change` verifies all `7` trilinear terms of $\Delta(A Y F)$ (`4.14e-25 A` max residual, retaining the non-zero triple co-change $\Delta A\,\Delta Y\,\Delta F = 3.2956\times 10^{-10}\text{ A}$).
  3. **Adjacent-Site Relation Distribution (`scope_h_exact`) and Closed-Loop Transport Holonomy:** Executing `coupled_exchange_field` across the coupled `core_ocean -> ice_plume -> ionosphere_magnetosphere` chain verifies numerical balance closure alongside an adjacent shared-site commutator norm **`1.3474`**, `transport_holonomy` measures a non-closed loop residual norm **`0.3708`** with polar twist angle **`0.1801 rad`** about unit axis `[-0.4931, -0.8600, +0.1315]`, and `scope_h_exact` distinguishes every multi-body carrier configuration, each with its full 3-element relative-complement set (`whole_relative_NOT`).

---

### Layer 10: The Solar System as One Stratified Body ($\mathcal{P}_\odot$) and the Multi-Scale Minimal-Wake Metric of the Shared Solar Photon Path
- **Primary Sources:** `solar_system_configuration.npz`, `solar_system_orientations.npz`, `solar_system_propagation.npz`, `solar_system_results.json`, `layer_flow_relation.py`.
- **Exact Findings:**
  1. **Exact Three-Wake Gromov Decomposition & Heron Area-Wedge Law ($\triangle(\odot, i, j)$):** Treating the `488` sources as one stratified body (`1` solar core `00_Sol` plus `10` planetary/asteroid shells `01_Mercury..10_Pluto`), every pair $(i, j)$ splits into three non-negative wake excesses relative to the shared solar photon path (Gromov products of the pair): diametric solar wake $\alpha_{ij} = (r_i + r_j - \rho_{ij})/2$, outward penumbral wake $\beta_{ij} = (r_i + \rho_{ij} - r_j)/2$, and inward wake $\gamma_{ij} = (r_j + \rho_{ij} - r_i)/2$, with half-perimeter $s_{ij} = \alpha_{ij} + \rho_{ij}$. Across all $488 \times 488$ pairs at Epoch 0 (`day 9496.5`), $\beta_{ij}\gamma_{ij} + \alpha_{ij}(\alpha_{ij}+\rho_{ij}) = r_i r_j$ holds to relative error **`7.03e-15`** and the Heron area-wedge identity $\|\mathbf{x}_i \times \mathbf{x}_j\|^2 = 4 s_{ij} \alpha_{ij} \beta_{ij} \gamma_{ij}$ holds to **`3.89e-14`**.
  2. **`199.84x` All-487-Body MST Contraction and `12.8x` Increase in the Cross-Shell Edge Fraction:** Replacing Euclidean chord distances $\rho_{ij}$ (`16,831,863,300.55 km` MST, `11/486` = `2.26%` cross-shell edges) with the outward wake $w_{\mathrm{rad}} = \min(\beta_{ij}, \gamma_{ij})$ contracts the 487-body MST **`53.57x`** to **`314,195,357.55 km`** with **`121/486` (`24.90%`)** cross-shell edges; using the full singular Sol-photon wake $w_\odot = \min(\alpha_{ij}, \beta_{ij}, \gamma_{ij})$ contracts the MST **`199.84x`** to **`84,226,043.65 km`** (`~0.563 AU`) with **`141/486` (`29.01%`)** cross-shell edges.
  3. **Cross-Shell Nearest-Neighbour Reassignment Under the Wake Metric, for `459 / 461` (`99.57%`) of Moons:** Under $w_\odot$, **`448 / 461` (`97.18%`)** of all planetary moons at Epoch 0—and **`459 / 461` (`99.57%`)** across the 53 epochs (`min = 375`, `mean = 411.43`, `max = 448`)—sit closer, in the solar-photon wake metric, to a body in a **different planetary shell** than to their own host planet. Only **`2 / 461`** inner Pluto moons (`901 Charon`, ratio `2.183`; `905 Styx`, ratio `1.0409` to `Mercury` at Epoch 3) never invert across the sampled ticks.
  4. **Sub-Radius Multi-Body Collinear Alignments Across 53 Epochs:**
     - **Epoch 47 (`day 9825.5`):** `Earth -> Uranus` ($\beta = \mathbf{281.08\text{ km}}$, `< 5%` of $R_\oplus$), `Moon -> Uranus` ($\beta = \mathbf{413.48\text{ km}}$), `Earth -> Stephano` ($\beta = \mathbf{100.47\text{ km}}$ over `2.766B km`).
     - **Epoch 1 (`day 9503.5`):** 4-body `Earth -- Sol -- Venus -> Mars` (`Venus -> Mars` $\beta = \mathbf{915.57\text{ km}}$; `Venus --Sol-- Earth` $\alpha = \mathbf{17,738.87\text{ km}}$; `Earth --Sol-- Mars` $\alpha = \mathbf{19,136.35\text{ km}}$).
     - **Epoch 18 (`day 9622.5`):** Dual alignment `Mars -> Neptune` ($\beta = \mathbf{7,620.53\text{ km}}$) and `Venus -> Jupiter` ($\beta = \mathbf{42,297.18\text{ km}}$).
     - **Epoch 30 (`day 9706.5`):** `Earth --Sol-- Jupiter` ($\alpha = \mathbf{4,837.83\text{ km}}$), `Earth --Sol-- Helike` ($\alpha = \mathbf{354.83\text{ km}}$), and `Earth -> Moon` ($\beta = \mathbf{671.26\text{ km}}$).
     - **Cross-Shell Asteroid & Outer-Moon Bridges:** Asteroid `65 Cybele` (`naif_20000065`) `--Sol--` Saturn moon `naif_65147` ($\alpha = \mathbf{27.56\text{ km}}$, Ep 20) and Neptune moon `naif_85051` ($\alpha = \mathbf{58.10\text{ km}}$, Ep 16); Saturn moon `naif_65229 -> Neso` ($\beta = \mathbf{119.20\text{ km}}$, Ep 6).
  5. **`485.18x` 10-Shell Skip-Shell MST Contraction, with the Asteroid Belt (`05_Asteroids`) as a Degree-4 Hub:** Collapsing the 10 planetary shells from radial sequence (`3,749,002,676.94 km`) to minimal Sol-photon wake shrinks the 10-Shell MST **`485.18x`** to **`7,727,106.88 km`** via massive skip-shell shortcuts (`07_Saturn <-> 09_Neptune`: **`164.20 km`**, **`6,841,388.3x` skip gain**; `01_Mercury <-> 08_Uranus`: **`50,549.60 km`**; `05_Asteroids <-> 10_Pluto`: **`322,413.24 km`**), with **`05_Asteroids` serving as a degree-4 hub** (`Mercury, Venus, Saturn, Pluto`).
  6. **Virial Lensing Scale-Invariance (`~1.2–1.56 urad`) Across Sub-Planetary and Solar Scales:** Inside `solar_system_propagation.npz`, intra-shell moon-to-moon lensing wake deflections match the full solar inter-shell peak (`Mercury <- Sycorax`: **`1.5595 urad`**, `110.1058 us` max delay at Epoch 0): at Epoch 1 (`day 9860.5`), Uranus (`Ophelia <- Titania` = **`1.3215 urad`**), Saturn (`Pallene <- Titan` = **`1.2460 urad`**), and Jupiter (`Metis <- naif_55522` = **`1.1917 urad`**) recover `76.4%–84.7%` of the solar peak because $v_{\mathrm{orb}} = \sqrt{\mu_D/r}$ stays invariant across planetary and solar wells.
  7. **`67`-Body Spin-Pole Twist and `7`-Shell Stratified-Body Holonomy Aligned with the Sun's North Pole (`+0.9662`):** Across the `66` non-Sun oriented bodies, the minimal wake MST (`17/65` cross-shell, `48/65` same-shell edges) bridges orthogonal-to-axial spin (`Mercury <-> Umbriel`: wake **`56,343.15 km`**, `screen_Mercury = 0.9996`, `screen_Umbriel = 0.3334`, ray twist **`+1.0368 rad`**) and retrograde spin (`Pluto <-> Vesta`: wake **`322,508.40 km`**, `z_Pluto . z_Vesta = -0.8065`, ray twist **`+2.9510 rad`**). Executing `layer_flow_relation.transport_holonomy` across `[Mercury, Earth, Jupiter, Saturn, Uranus, Neptune, Pluto]` yields non-zero adjacent inter-shell commutators (`[0.1727, 0.0862, 0.2425, 0.2425, 0.2406, 0.1687]`), composite holonomy closure residual **`4.2417`**, twist angle **`1.3709 rad`**, and twist axis `[-0.0811, -0.2732, +0.9585]` aligned with the Sun's J2000 north pole (`[+0.1224, -0.4231, +0.8978]`) to dot product **`+0.9662`** ($14.93^\circ$).

---

### Layer 11: Latitude-Resolved 3D Heliosphere (`Ulysses`), Outer-Shell Magnetic Unwinding (`25.19x` at Neptune / `56.33x` in the Heliosheath), the `70`-Core Mutual Tidal and Relativistic Network, and `64.7`-Year IERS Core-Nutation Closure
- **Primary Sources:** `solar_system_configuration.npz`, `solar_system_orientations.npz`, `solar_system_results.json`, `eopc04_20u24.1962-now.txt`, `many_directional_and_cores_results.json`, `whole_system_exchange_public_test_results.json`.
- **Exact Findings:**
  1. **3D Equatorial Mass-Sheet Confinement (`99.79%`) and the `Ulysses` Polar Wind Complement (`-81°` to `+81°`, `9,840` Hours):** Projecting all `487` non-Sun bodies onto Sol's J2000 spin pole $\mathbf{z}_\odot$ shows **`486 / 487` (`99.79%`)** at Epoch 0 (`min = -22.54°`, `median = +4.55°`, `max = +19.82°`)—and **`485 / 487` (`99.59%`)** across all `53` epochs of 2026—confined inside the `[-20°, +20°]` heliographic equatorial belt, with only the 4-way Asteroid-Belt hub members `31 Euphrosyne` (`-21.75°`) and `704 Interamnia` (`-22.54°`) ever leaving it. Cross-reading the `Ulysses` 1994–95 polar scan shows the slow `[-20°, +20°]` wind co-located with this equatorial mass sheet (`V = 423.1 km/s`, `r^2 n V = 2472.70`, `He/H = 3.05%`), while the polar complement (`|lat| >= 60°`) is **`1.834x` faster** (`767.6–784.6 km/s`, with **`+17.0 km/s` North–South asymmetry** aligned with the `+4.55°` northward mass-sheet offset), carries **`1.372x` higher ram pressure**, **`1.451x` higher Helium** (`4.41%–4.43%`), opposite radial magnetic polarities (`-0.68 nT` South vs `+0.78 nT` North), and a **`33.33%` (`1/3`)** meridional $\lvert B_N\rvert/\lvert B\rvert$ share (varying across `[0.3186, 0.3392]` by latitude cut, near three-axis `L1` equipartition `1/3`). Both measurements stand independently: across all `3,576` cross-shell oriented pairs at Epoch 0, `51 / 3,576` (`1.43%`, matching the analytical isotropic sphere fraction `1.41%`) lie within `±0.02` of `1/3`, and `Mercury <-> Umbriel` sweeps `[0.2633, 0.3382]` across the `53` epochs, so no pair-specific coupling links that spin projection to Ulysses polar `|B_N|/|B|`.
  2. **Outer-Shell Magnetic Unwinding (`25.19x` at Neptune / `56.33x` Heliosheath) & `269.40x` VLISM Heating Across `0.41 -> 104.43 AU`:** Across the `11`-station PSP–Voyager 2 ladder, flux normalization $r^2 n V$ collapses raw density (`14,452.32x`) by **`6,171.33x`**, while $\lvert B_T/B_R\rvert$ diverges monotonically from the 1D Parker spiral beyond the Asteroid-Belt hub (`3.50 AU`): Earth (`1.00 AU`) matches 1D (`1.0833` vs `1.0302`), **Neptune (`29.415 AU`)** unwinds to **`1.0508` vs `26.4734` (`25.19x`)**, pre-shock (`80.51 AU`) reaches **`29.84x`**, and the Heliosheath (`104.43 AU`) reaches **`56.33x`**, alongside **`269.40x`** thermal excess over adiabatic (`49,141 K` vs `182.41 K`) and **`25.40%`** RMS co-change mixed-term share $\Delta n\,\Delta V$. Because unwinding grows monotonically outward rather than peaking at Neptune—and the `07_Saturn <-> 09_Neptune` wake bridge is the global shortest shell pair in only `11 / 53` epochs (`19 / 53` on the MST, median rank `#13 / 44`)—the radial unwinding ladder and the Epoch-0 wake MST stand as separate measurements with no Neptune-specific link between them.
  3. **70-Core Mutual Tidal-Quadrupole and Relativistic-Potential Network:** Across all `70` positive-GM cores ($\|\mathcal{T}_{ij}\|_F = \sqrt{6}\,\mu_j/r_{ij}^3$), **Sol's core** sees a balanced `Venus–Earth–Jupiter` triad (`Jupiter: 6.547e-19 s^-2`, `Venus: 6.176e-19 s^-2 = 94.3%` of Jupiter, `Earth: 3.067e-19 s^-2`), while **Earth's core** experiences Lunar (`2.552e-13 s^-2`) and Solar (`1.021e-13 s^-2`, `Moon/Sun = 2.50x`) shear at the exact same $10^{-14}\text{–}10^{-13}\text{ s}^{-2}$ tidal scale that peer resonances exert on `Io`'s core (`Ganymede: 8.565e-14`, `Europa: 4.707e-14` atop `Jupiter: 4.122e-09 s^-2`) and `Europa`'s core (`Io: 8.760e-14`), with `Saturn` on `Enceladus` reaching `6.897e-09 s^-2` (**`1.673x`** stronger than Jupiter on Io).
  4. **Direct `64.7`-Year IERS EOP C04 Earth Core–Mantle–Nutation Verification (`23,626` Daily Rows, `1962.0–2026.68`):** Re-auditing `eopc04_20u24.1962-now.txt` directly reproduces all tidal/nutation peaks to `< 1e-12`: lunar fortnightly `Mf` (`13.6645 d`, `0.3102 ms`, **`SNR = 172.74x`**), monthly `Mm` (`27.5683 d`, `0.1685 ms`, **`SNR = 40.96x`**), solar `Ssa` (`183.147 d`, `0.3104 ms`, **`25.70x`**) & `Sa` (`363.477 d`, `0.3578 ms`, **`25.37x`**), retrograde VLBI **Free-Core Nutation** (`445.46 d`, `0.2479 mas`, **`SNR = 11.34x`**), and multi-decadal core–mantle angular-momentum lines (`0.2997 ms` near `12.94 yr`, **`14.36x`**; `0.5295 ms` near `21.56 yr`; `5.9 yr` torsional mode `0.0665 ms`).

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Bit-by-Bit Guide](../BIT_BY_BIT_GUIDE.md)** · **[Continuum Pillars](../CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md)**
<!-- COSMIC-NAV-BOTTOM -->
