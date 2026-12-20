#!/usr/bin/env python3
"""Normalized First-Principles Operator, Concept, Atlas & Synthesis Builder (`dossiers/`).

Provides:
  1. `OPERATOR_DOSSIER_SPECS`: First-principles specifications for the 13 core symbolic/punctuation
     operators (`()`, `-`, `+`, `*`, `/`, `&`, `^`, `%`, `!`, `?`, `,`, `:`, `//s`) in `OPERATORS/`.
  2. `CONCEPT_DOSSIER_SPECS`: First-principles specifications for the shared structural concept
     dossiers (`SCENE`, `INDEX`, `EQUIPOISE`) in `CONCEPTS/`.
  3. `render_operator_or_concept_dossier(...)`: Clean 5-section dossier renderer delegating to the
     Step-1 verification renderers in `completion_of_understanding.py` and `implicative_math_engine.py`
     without loss of detailed domain/projection structure.
  4. `build_operators_concepts_and_synthesis(...)`: Generates all operator, concept, foundational,
     numeral, and presentation dossiers along with `OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md`,
     `CONCEPTS/00_SCENE_AND_INDEX_ATLAS.md`, and `CROSS_DOSSIER_SYNTHESIS_AND_EVOLUTION_LEDGER.md`.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any


def _popcount(v: int) -> int:
    return bin(v).count("1") if v >= 0 else bin(-v).count("1")


def _format_structured_field(label: str, val: str) -> list[str]:
    """Format a single- or multi-line specification field cleanly as Markdown bullets."""
    if "\n" not in val:
        return [f"- **{label}**: {val}"]
    raw_lines = val.splitlines()
    first = raw_lines[0]
    if first.lstrip().startswith(("1. ", "- ", "* ")):
        out = [f"- **{label}**:", "  " + first.lstrip()]
    else:
        out = [f"- **{label}**: {first}" if first.strip() else f"- **{label}**:"]
    for ln in raw_lines[1:]:
        if not ln.strip():
            out.append("")
        elif ln.startswith("  "):
            out.append(ln)
        else:
            out.append("  " + ln)
    return out


# ============================================================================
# 0. LIVE BESPOKE SECTION BUILDERS (NULL-PLACE PARTITIONS, PRCT & RUN COUPLE)
# ============================================================================

def _gfm_safe(val: Any) -> str:
    """Escape raw pipes and collapse newlines so dynamic strings never break GFM table columns."""
    txt = " ".join(str(val).splitlines()).strip()
    return txt.replace("\\|", "\x00").replace("|", "\\|").replace("\x00", "\\|")


def _fmt_interval_pair(pair: tuple[int, int] | list[int]) -> str:
    lo, hi = int(pair[0]), int(pair[1])
    return f"`{lo}`" if lo == hi else f"`[{lo}, {hi}]`"


def _compute_affine_run_class(vec: tuple[int, ...]) -> tuple[int, int, int, int, int]:
    """Compute exact integer `(W, M, u, v, C)` for binary parity word `vec` in `{0, 1}^L`,
    where `x_0 = u + W*q` steps to `x_L = v + M*q` and `W*x_L = M*x_0 + C`."""
    u = 0
    v = 0
    c_acc = 0
    w_scale = 1
    m_gain = 1
    for bit in vec:
        if (v & 1) != bit:
            u += w_scale
            v += m_gain
        if bit == 0:
            v >>= 1
        else:
            v = (3 * v + 1) >> 1
            c_acc = 3 * c_acc + w_scale
            m_gain *= 3
        w_scale <<= 1
    return w_scale, m_gain, u, v, c_acc


def _bespoke_concept_scene_sections(
    ax_mod: Any,
    scene_cache: dict[str, dict[str, Any]],
    greek_op_cache: dict[str, dict[str, Any]],
    num_duel3_mod: Any,
) -> list[tuple[str, str]]:
    """Render the 3 bespoke landmark sections (Sections 4, 5, 6) for `CONCEPT-SCENE`."""
    del num_duel3_mod
    import role_coordinates_and_null_places as rcnp_mod

    archetype_order = (
        ("I_NULL_BOUNDARY_EXCLUSION", "Archetype I"),
        ("II_NULL_FORBIDDEN_PAIRS_FREE_PRODUCT", "Archetype II"),
        ("III_UNIFORM_FIBER_BUNDLE", "Archetype III"),
        ("IV_MIXED_RANK_DROP_STRATUM", "Archetype IV"),
        ("V_INTRINSIC_GAUGE_NULLSPACE", "Archetype V"),
    )
    by_arch: dict[str, list[str]] = {k: [] for k, _ in archetype_order}
    scene_master_rows: list[str] = []

    for sref in ax_mod.ALPHABET_SCENE_REFS:
        sm = scene_cache[sref]
        arch_info = rcnp_mod.classify_scene_null_archetype(sm)
        aid = arch_info["archetype_id"]
        by_arch[aid].append(sref)
        short_arch = dict(archetype_order)[aid]
        c_agree = sm["prct_sig_empty"]
        c_obs1 = sm["prct_sig_further_only"]
        c_obs2 = sm["prct_sig_primary_only"]
        c_neither = sm["prct_sig_both"]
        assert c_agree + c_obs1 + c_obs2 + c_neither == sm["carrier_size"]
        xor_gap = sm.get("prct_sig_xor_nonclosed_count", 0)
        hp_str = _fmt_interval_pair(sm["primary_horizon_min_max"])
        hom_str = _fmt_interval_pair(sm["joint_horizon_min_max"])
        u_str = _fmt_interval_pair(sm["unresolved_U_primary_min_max"])
        nr_val = sm.get("shared_not_maybes_count", 0)
        contingency_cell = f"`({c_agree}, {c_obs1}, {c_obs2}, {c_neither})` (`xor_gap={xor_gap}`)"
        scene_master_rows.append(
            f"| `{sref}` | **{short_arch}** | `{sm['carrier_size']}` | {hp_str} | "
            f"{hom_str} | {u_str} | `{nr_val}` | {contingency_cell} |"
        )

    arch_counts = [len(by_arch[k]) for k, _ in archetype_order]
    assert arch_counts == [1, 1, 4, 16, 11], f"Unexpected scene archetype partition: {arch_counts}"
    assert sum(arch_counts) == 33

    arch_defining_math = {
        "I_NULL_BOUNDARY_EXCLUSION": "$E(x) = 0,\\; \\lvert N(R)\\rvert = 0,\\; \\lvert H(p)\\rvert = \\lvert K\\rvert$",
        "II_NULL_FORBIDDEN_PAIRS_FREE_PRODUCT": "$\\lvert N(R)\\rvert = 0,\\; E(x) > 0,\\; \\lvert H(\\Omega)\\rvert = 1$",
        "III_UNIFORM_FIBER_BUNDLE": "$U_{\\min} > 0,\\; \\lvert N(R)\\rvert > 0,\\; \\lvert H(\\Omega)\\rvert = 1$",
        "IV_MIXED_RANK_DROP_STRATUM": "$U_{\\min} = 0 < U_{\\max},\\; \\lvert H(\\Omega)\\rvert = 1$",
        "V_INTRINSIC_GAUGE_NULLSPACE": "$\\max \\lvert H(\\Omega)\\rvert > 1$ (surviving symmetry fiber)",
    }

    arch_summary_rows: list[str] = []
    for key, short_label in archetype_order:
        meta = rcnp_mod.SCENE_NULL_ARCHETYPES_META[key]
        members = by_arch[key]
        rep_str = ", ".join(f"`{m.split(':', 1)[-1]}`" for m in members[:3])
        if len(members) > 3:
            rep_str += f" (+{len(members) - 3} more)"
        law_txt = _gfm_safe(meta["nucleation_law"])
        title_txt = _gfm_safe(meta["title"])
        arch_summary_rows.append(
            f"| **{short_label}** ({title_txt}) | {arch_defining_math[key]} | **`{len(members)}`** | {rep_str} | {law_txt} |"
        )

    sec4_body = "\n".join(
        [
            "Every verified equation scene $K$ induces a two-observation contingency partition around its anchor $x \\in K$, splitting $K$ into four disjoint agreement/disagreement cells $(F_\\varnothing,\\, F_{\\{1\\}},\\, F_{\\{0\\}},\\, F_{\\{0,1\\}})$ of sizes $(\\lvert H(\\Omega; x)\\rvert,\\, U_1(x),\\, U_2(x),\\, E_{12}(x))$ summing to $\\lvert K\\rvert$, alongside the global forbidden-pair set $N(R) = (I_1 \\times I_2) \\setminus A(R)$. Classifying where these invariants vanish partitions all **33 verified scenes** into **five mutually exclusive Null-Place Archetypes (`1 + 1 + 4 + 16 + 11 = 33`)**:",
            "",
            "| Null-Place Archetype | Defining Null / Gauge Invariant | Count | Representative Scenes | Structural Mechanism |",
            "|---|---|---:|---|---|",
            *arch_summary_rows,
            "",
            "### Complete 33-Row Master Scene Null-Place Table",
            "",
            "| Scene (`domain:scene_name`) | Archetype | $\\lvert K\\rvert$ | $\\lvert H(p)\\rvert$ | $\\lvert H(\\Omega)\\rvert$ | `U` Range | $\\lvert N(R)\\rvert$ | 4-Cell Contingency `(Agree, Obs1Only, Obs2Only, Neither)` |",
            "|---|---|---:|---|---|---|---:|---|",
            *scene_master_rows,
        ]
    )

    # Section 5: 21 Typed Greek Operations (4 + 2 + 8 + 7 = 21)
    greek_order = (
        ("G1_INJECTIVE_NULL_ALIAS_EMBEDDING", "Regime G1"),
        ("G2_EXACT_DIRECT_PRODUCT_DECOMPOSITION", "Regime G2"),
        ("G3_SINGLETON_JOINT_QUOTIENT", "Regime G3"),
        ("G4_NON_SINGLETON_GAUGE_FIBER", "Regime G4"),
    )
    by_greek: dict[str, list[str]] = {k: [] for k, _ in greek_order}
    greek_rows: list[str] = []

    for gop in ax_mod.GREEK_OPERATOR_NAMES:
        gm = greek_op_cache[gop]
        g_info = rcnp_mod.classify_greek_op_null_regime(gm)
        gid = g_info["regime_id"]
        by_greek[gid].append(gop)
        short_reg = dict(greek_order)[gid]
        hp_str = _fmt_interval_pair(gm["primary_horizon_min_max"])
        hf_str = _fmt_interval_pair(gm["further_horizon_min_max"])
        hom_str = _fmt_interval_pair(gm["joint_horizon_min_max"])
        u_str = _fmt_interval_pair(gm["unresolved_U_primary_min_max"])
        nr_val = gm.get("shared_not_maybes_count", 0)
        grid_str = f"`{gm['distinct_primary_count']}x{gm['distinct_further_count']}={gm['used_product_size']}`"
        greek_rows.append(
            f"| `{gop}` | **{short_reg}** | `{gm['carrier_size']}` | {hp_str} | {hf_str} | "
            f"{hom_str} | {u_str} | {grid_str} | `{nr_val}` |"
        )

    greek_counts = [len(by_greek[k]) for k, _ in greek_order]
    assert greek_counts == [4, 2, 8, 7], f"Unexpected Greek regime partition: {greek_counts}"
    assert sum(greek_counts) == 21

    greek_def_math = {
        "G1_INJECTIVE_NULL_ALIAS_EMBEDDING": "$U(x) = 0$ globally, $\\lvert H(\\Omega)\\rvert = 1$",
        "G2_EXACT_DIRECT_PRODUCT_DECOMPOSITION": "$\\lvert N(R)\\rvert = 0$ ($8 \\times 16 = 128$), $U > 0$, $\\lvert H(\\Omega)\\rvert = 1$",
        "G3_SINGLETON_JOINT_QUOTIENT": "$\\lvert N(R)\\rvert > 0,\\; U_{\\max} > 0,\\; \\lvert H(\\Omega)\\rvert = 1$",
        "G4_NON_SINGLETON_GAUGE_FIBER": "$\\max \\lvert H(\\Omega)\\rvert > 1$ (intentional symmetry/torsion quotient)",
    }

    greek_summary_rows: list[str] = []
    for key, short_label in greek_order:
        meta = rcnp_mod.GREEK_OP_NULL_REGIMES_META[key]
        ops_str = ", ".join(f"`{op}`" for op in by_greek[key])
        law_txt = _gfm_safe(meta["nucleation_law"])
        greek_summary_rows.append(
            f"| **{short_label}** | {greek_def_math[key]} | **`{len(by_greek[key])}`** | {ops_str} | {law_txt} |"
        )

    sec5_body = "\n".join(
        [
            "Across the **21 typed Greek operations** (`ax_mod.GREEK_OPERATOR_NAMES`), the same null-place invariants classify how primary arithmetic/combinatorial projections interact with their companion coordinates into **four exact regimes (`4 + 2 + 8 + 7 = 21`)**:",
            "",
            "| Regime | Defining Invariant | Count | Operations | Structural Role |",
            "|---|---|---:|---|---|",
            *greek_summary_rows,
            "",
            "### Complete 21-Row Typed Greek Operation Null-Place Table",
            "",
            "| Operation | Regime | $\\lvert K(\\mathrm{op})\\rvert$ | $\\lvert H(p)\\rvert$ | $\\lvert H(f)\\rvert$ | $\\lvert H(\\Omega)\\rvert$ | `U` Range | Marginal Grid $\\lvert U(R)\\rvert$ | $\\lvert N(R)\\rvert$ |",
            "|---|---|---:|---|---|---|---|---|---:|",
            *greek_rows,
        ]
    )

    # Section 6: Native grammatical and material participation
    sec6_body = "\n".join(
        [
            "“Motion” and “rest” can be distinguished when the scene supplies them; they are not two grammatical registers into which every assertion falls. A mathematical law, an evolving arrangement, a possible occurrence, an observation, a calculation, a proof and their inscription can participate together. The surrounding conditions determine the function of particular words, notation and their placement.",
            "",
            "- In the Collatz scene, a start **descends below itself** refers to an attained relative inequality under the actual iteration. A statement that a start **can descend** has a different quantifier. Neither licenses a universal trajectory bound by itself. A standing criterion can participate in an event without itself being a moving object.",
            "- In an affine run $u+Wq$ and $v+Mq$, expressing the relation as “takes” is legitimate when the specified map acts on those inputs; neither the word nor the ordered display defines a privileged direction in a different scene.",
            "- At the thermal junction, “matched” can retain arbitrary support motion under maintained damping, but a sustained match with heating-induced damping forces zero junction velocity. The word, aspect, duration, heat law and measurement together discern the result. Negating “motion” or replacing the verb cannot supply that relation. See [the heated contact](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#what-if-the-motion-itself-changes-the-damping).",
            "- In the equal-rate contact network above, “each conductance is unknown” and “the same conductance is unknown” allow different arrangements. The scope of a determiner and all the actual contacts participate; the resulting algebra distinguishes a feasible triangle from one that cannot occur.",
            "",
            "Read grammatical constructions, punctuation, grouping, diagrams, whitespace and mathematical notation with the same accountability. An aspect, spatial relation, implication, modality, restriction, comparison, attribution, omission or reference may contribute independently or jointly here; what it does is discerned in the whole field of fields, not assigned by its name. The [shared working source](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/plugins/presentation-accountability/skills/presentation-accountability/SKILL.md) gives further resources. The purpose is to make each actual claim and its consequences discernible, not to identify every sentence with a preselected partition.",
            "",
            "### Five Distinct Negation and Complement Operations Across a Scene",
            "",
            "Conflating bitwise flips, set complements, forbidden pairs, and rounding reflections causes false closure claims. These five complement operations in the present constructions must remain strictly typed; other scenes need not have these operations:",
            "",
            "| Level | Operation & Formula | Carrier & Ambient Bound | Involution / Conservation Law | What It Excludes or Swaps |",
            "|---|---|---|---|---|",
            "| **1. 7-Bit Register Flip** | $c' = \\mathtt{0x7F} \\oplus c = 127 - c$ | Fixed 7-bit ASCII cube $\\mathbb{F}_2^7$ (`128` words) | $c + c' = 127$, $\\mathrm{wt}(c) + \\mathrm{wt}(c') = 7$, preserves shared `[7,3,3]` code core | Mirrors punctuation/digits `0x20..0x3F` onto `@, A..Z, [_]` `0x40..0x5F` |",
            "| **2. Width-Wall / 2-Adic Flip** | $\\sigma_w(x) = (2^w - 1) \\oplus x$ and $n(z) = -1 - z$ | Finite register $\\{0..2^w-1\\}$ or unbounded $\\mathbb{Z}$ | $(-x) \\bmod 2^w = (\\sigma_w(x) + 1) \\bmod 2^w$; $z + n(z) = -1$ flips parity | Separates carry-free ones'-complement bit inversion from additive negation |",
            "| **3. Carrier Exclusion (`!`)** | $K \\setminus H(x; J) = \\{y \\in K : q(J; y) \\ne q(J; x)\\}$ | Declared finite verification scene $K$ | $U(x; J) + E(x; J) = M(x)$; involutive only while $K$ stays fixed | Rules out states incompatible with retained observations $J$ (`E` states) |",
            "| **4. Forbidden Joint Pairs** | $N(R) = (I_1 \\times I_2) \\setminus A(R)$ | Marginal output grid $U(R) = I_1 \\times I_2$ | $\\lvert U(R)\\rvert = \\lvert A(R)\\rvert + \\lvert N(R)\\rvert$; vanishes iff the recorded joint output set is the full product of its marginals; this does not imply independent native parameters or multiplicities | Isolates phantom cross-channel combinations never co-realized on any $x \\in K$ |",
            "| **5. Floor / Ceiling Section Swap** | $\\lfloor x \\rfloor + (-\\lfloor -x \\rfloor) = \\lfloor x \\rfloor + \\lceil x \\rceil$ | Real/rational quotients $x = b n / m \\in \\mathbb{Q}$ and deck $\\{0..B-1\\}$ | $\\lceil x \\rceil - \\lfloor x \\rfloor = [x \\notin \\mathbb{Z}]$; $V(m,B) \\sqcup H(m,B) = \\{0..B-1\\}$ | Swaps lower attained staircase $V(m,B)$ against upper omitted cut set $H(m,B)$ |",
            "",
            "### Five Centrality Biases Removed Across Scenes, Charts & Models",
            "",
            "1. **Radix & Single-Plane Bias ($\\chi(a b^j) = \\chi(a)(-1)^{H j}$)**: For any odd prime $p$ and coprime base $b$ ($L = \\operatorname{ord}_p(b)$, $H = (p-1)/L$), quadratic character along the orbit alternates iff $H$ is odd. At $p = 7$, $A = \\{1, 2, 4\\}$ ($x^3 + x + 1$) and $B = \\{3, 5, 6\\} = -A$ ($x^3 + x^2 + 1$) form two co-equal projective planes of order $2$ sharing only $\\{0, \\mathbf{1}_7\\}$ (`42 = 21 + 21` affine group split, Betti `(1, 8, 0)`). Power-of-2 / byte / hex radices ($b \\equiv 1, 2, 4 \\pmod 7$) stay on one plane under shift motion, whereas $b = 10 \\equiv 3 \\pmod 7$ exchanges $A \\leftrightarrow B$ at every step ([`spectral_deconvolution_and_secded_stream.py`](../demonstrators/spectral_deconvolution_and_secded_stream.py)).",
            "2. **Single-Model Conservation & Central-Hub Port Bias (`77 / 140 / 168` Arbitrage)**: On the `42`-contact `7`-port `14`-parity monitor $(d_s, c_s)$, neither unconstrained placement (`1,024` words, `616` size-10 families) nor conserved population ($\\sum_s c_s = 0$, `512` words, `1,232` size-9 families) stands alone: their delta has `77` invariant 4-footprints, `140 = 28 + 112` odd footprints absent under conservation, and `168` minimal 6-footprints (each uniquely two disjoint triples), while every one of the `14` readings appears in `792 / 1,232` sufficient balanced families (`0` hub centrality, $\\operatorname{im}_{\\mathrm{free}} = \\operatorname{im}_{\\mathrm{bal}} \\cup (\\operatorname{im}_{\\mathrm{bal}} \\oplus P)$; [`sensor_calibration_permutation_tomography.py`](../demonstrators/sensor_calibration_permutation_tomography.py)).",
            "3. **State Displacement vs. Observer Seating Delta (`d` vs. `rd`)**: Aligning cyclic polynomial coefficient order ($\\alpha^i = c_0 + c_1 x + c_2 x^2$) with bit-reversed numeral order leaves observer reading delta $\\mathrm{rd} = 0$ on the `3` palindromic syndromes $\\{010, 101, 111\\}$ (`64` 7-bit words including `000`) and $\\mathrm{rd} = 101_2$ on the `4` chiral syndromes (`64` words), keeping state residual $d$ distinct from observer chart delta $\\mathrm{rd}$ ([`non_von_neumann_epoch_and_untime_control.py`](../demonstrators/non_von_neumann_epoch_and_untime_control.py)).",
            "4. **Composite Readout-Complement Kernel & Unitary Local-Factor Separation**: Across any base $b \\ge 2$ and modulus $m \\ge 2$, $W_N(r) + W_N((-r)\\bmod m) = (b^N - 1)[r \\ne 0] + [r \\in K_N \\wedge r \\ne 0]$ ($K_N = \\{r : m \\mid b^N r\\}$), while unitary residue-cycle determinants $\\det(I - \\rho p^{1/2-s}U)$ have zeros on $\\operatorname{Re}(s) = \\frac{1}{2} + \\frac{\\log\\rho}{\\log p}$ (`1/2` iff $\\rho = 1$) yet differ from Riemann Euler coefficients $1/n$ already at $n = 1$ whenever $L > 1$.",
            "5. **Rectangular Aspect-Ratio & Hard-Threshold Spectral Bias**: On rectangular $M \\times N$ Casorati patches ($\\lambda_\\pm = \\sigma(\\sqrt{M}\\pm\\sqrt{N})$), $D(y) = (y^2 - \\lambda_+^2)(y^2 - \\lambda_-^2)$ separates unbiased spike magnitude $\\theta_{\\mathrm{spike}}(y)^2 = \\frac{1}{2}(y^2 - \\frac{\\lambda_+^2+\\lambda_-^2}{2} + \\sqrt{D(y)})$ from subspace-cosine-weighted Frobenius reconstruction $\\eta_{\\mathrm{GD}}(y)^2 = \\theta_{\\mathrm{spike}}(y)^2 c_U^2 c_V^2 = D(y)/y^2$, eliminating both hard-threshold boundary bias and square-matrix ($\\lambda_- = 0$) aspect bias ([`spiked_casorati_svd_and_fd_epoch_sieve.py`](../demonstrators/spiked_casorati_svd_and_fd_epoch_sieve.py)).",
        ]
    )

    return [
        ("The Five Null-Place Scene Archetypes — Exact 1 + 1 + 4 + 16 + 11 = 33 Partition", sec4_body),
        ("The Four Null-Place Regimes of the 21 Typed Greek Operations — Exact 4 + 2 + 8 + 7 = 21 Partition", sec5_body),
        ("What actually participates in the wording?", sec6_body),
    ]


def _bespoke_concept_prct_sections(
    ax_mod: Any,
    scene_cache: dict[str, dict[str, Any]],
    greek_op_cache: dict[str, dict[str, Any]],
    num_duel3_mod: Any,
) -> list[tuple[str, str]]:
    """Render the 2 bespoke live-computed sections for `CONCEPT-PRCT`."""
    del ax_mod, greek_op_cache
    import role_coordinates_and_null_places as rcnp_mod

    six_scenes = (
        (
            "interaction_constitution:admission_joint_parameters",
            "All 4 cells unit-inhabited (`|N(R)| = 0` free 2x2 product) -> full $\\mathbb{F}_2^2$ Boolean group (`xor_gap = 0`)",
        ),
        (
            "interaction_constitution:holonomy_not_emission",
            "Null boundary exclusion (`E = 0` kills `{0}` and `{0,1}`) -> 2-element subgroup $\\{\\varnothing, \\{1\\}\\}$ (`xor_gap = 0`)",
        ),
        (
            "interaction_constitution:alphabet_encoding_return",
            "Null reverse alias (`U_2 = 0`: Obs 2 refines Obs 1) -> $\\{1\\} \\triangle \\{0,1\\} = \\{0\\}$ missing (`xor_gap = 1`)",
        ),
        (
            "interaction_constitution:quantum_context_return",
            "Null joint-exclusion cell (`E_12 = 0`: $H(p) \\cup H(f) = K$) -> $\\{1\\} \\triangle \\{0\\} = \\{0,1\\}$ missing (`xor_gap = 1`)",
        ),
        (
            "interaction_constitution:passive_storage_balance",
            "Null reverse alias (`U_2 = 0`: velocity/quench refines energy shell) -> $\\{1\\} \\triangle \\{0,1\\} = \\{0\\}$ missing (`xor_gap = 1`)",
        ),
        (
            "interaction_constitution:maxwell_flux_bound",
            "Surviving gauge core (`|H(Omega)| = 4 > 1`) with all 4 cells inhabited -> full $\\mathbb{F}_2^2$ closure (`xor_gap = 0`)",
        ),
    )

    contingency_rows: list[str] = []
    for sref, mechanism_desc in six_scenes:
        sm = scene_cache[sref]
        arch_short = rcnp_mod.classify_scene_null_archetype(sm)["code"].split(" (")[0]
        c_empty = sm["prct_sig_empty"]
        c_fonly = sm["prct_sig_further_only"]
        c_ponly = sm["prct_sig_primary_only"]
        c_both = sm["prct_sig_both"]
        assert c_empty + c_fonly + c_ponly + c_both == sm["carrier_size"]
        xor_gap = sm.get("prct_sig_xor_nonclosed_count", 0)
        nr_val = sm.get("shared_not_maybes_count", 0)
        contingency_rows.append(
            f"| `{sref}` | {arch_short} | `{sm['carrier_size']}` | "
            f"`({c_empty}, {c_fonly}, {c_ponly}, {c_both})` | `{nr_val}` | **`{xor_gap}`** | {mechanism_desc} |"
        )

    sec_contingency_body = "\n".join(
        [
            "At any anchor $x \\in K$ of a two-observation scene $J = \\{0, 1\\}$, the disagreement-signature map $\\Sigma_x(y) = \\{j \\in \\{0, 1\\} : q_j(y) \\ne q_j(x)\\}$ partitions $K$ into four disjoint contingency cells:",
            "",
            "$$F_\\varnothing = H(\\Omega; x), \\quad F_{\\{1\\}} = H(x; \\{0\\}) \\setminus H(\\Omega; x)\\; (U_1), \\quad F_{\\{0\\}} = H(x; \\{1\\}) \\setminus H(\\Omega; x)\\; (U_2), \\quad F_{\\{0,1\\}} = K \\setminus \\bigl(H(x; \\{0\\}) \\cup H(x; \\{1\\})\\bigr)\\; (E_{12}),$$",
            "",
            "satisfying $\\lvert F_\\varnothing\\rvert + \\lvert F_{\\{1\\}}\\rvert + \\lvert F_{\\{0\\}}\\rvert + \\lvert F_{\\{0,1\\}}\\rvert = \\lvert K\\rvert$. Comparing six contrasting scenes exposes the exact algebraic reason why inhabited signature sets fail Boolean symmetric-difference (`XOR`) closure whenever **exactly three** of the four cells are non-empty:",
            "",
            "| Scene (`domain:scene_name`) | Null Archetype | $\\lvert K\\rvert$ | `(\\|F_empty\\|, \\|F_{1}\\|, \\|F_{0}\\|, \\|F_{0,1}\\|)` | $\\lvert N(R)\\rvert$ | `xor_gap` | Null-Cell Obstruction / Closure Mechanism |",
            "|---|---|---:|---|---:|---:|---|",
            *contingency_rows,
            "",
            "- **Why Null Contingency Cells Force `xor_gap > 0` (Lagrange Subgroup Obstruction on $\\mathbb{F}_2^2$)**:",
            "  Because $x \\in F_\\varnothing$ guarantees $\\varnothing \\in \\mathrm{im}(\\Sigma_x)$, any subset of $\\mathcal{P}(\\{0, 1\\}) \\cong \\mathbb{F}_2^2$ closed under symmetric difference $\\triangle$ must be a linear subspace of $\\mathbb{F}_2^2$, so its cardinality must divide $4$ ($\\lvert\\mathrm{im}(\\Sigma_x)\\rvert \\in \\{1, 2, 4\\}$ — **never `3`**):  ",
            "  1. **Strict-Refinement Obstruction ($U_2 = \\lvert F_{\\{0\\}}\\rvert = 0$ with $U_1 > 0, E_{12} > 0$)**: In `alphabet_encoding_return` `(1, 1, 0, 115)` and `passive_storage_balance` `(1, 7, 0, 17)`, Observation 2 refines Observation 1 so no candidate matches Observation 2 while failing Observation 1 ($F_{\\{0\\}} = \\varnothing$). Yet $\\{1\\}$ and $\\{0, 1\\}$ are both inhabited, and their symmetric difference $\\{1\\} \\triangle \\{0, 1\\} = \\{0\\} \\notin \\mathrm{im}(\\Sigma_x)$ lands squarely in the empty cell (`xor_gap = 1`).",
            "  2. **Full-Union-Cover Obstruction ($E_{12} = \\lvert F_{\\{0,1\\}}\\rvert = 0$ with $U_1 > 0, U_2 > 0$)**: In `quantum_context_return` `(1, 4, 2, 0)` at the maximally mixed origin, every equatorial/polar Bloch state agrees with either longitudinal $Z$-populations or transverse coherence ($H(p) \\cup H(f) = K \\iff F_{\\{0,1\\}} = \\varnothing$). Thus $\\{1\\}$ and $\\{0\\}$ are both inhabited while $\\{1\\} \\triangle \\{0\\} = \\{0, 1\\} \\notin \\mathrm{im}(\\Sigma_x)$ is unattained (`xor_gap = 1`).",
        ]
    )

    witness_sigs = list(getattr(num_duel3_mod, "_PRCT_WITNESS_SIGS", ()))
    assert [sig for _, sig, _ in witness_sigs] == [1, 0, 2, 1, 10, 3], f"Unexpected PRCT witness tuple: {witness_sigs}"

    witness_rows_meta = (
        (
            "w1",
            witness_sigs[0][1],
            "ISO/IEC 40314 (MathML)",
            "`<msup><mi>T</mi><mn>2</mn></msup>` vs. `<apply><power/>` / `<selector/>`",
            "Visual `<msup>` layout leaves `w1 = 1` unresolved homograph / cross-covariance defect (`cov(2s, s) - cov(s, s) = 2 - 1 = 1`) until `<semantics>` binds Content AST",
        ),
        (
            "w2",
            witness_sigs[1][1],
            "ISO/IEC 40314 (MathML)",
            "Injective `<semantics>` AST & even map $x^2$ on $\\{-1, +1\\}$",
            "Pairing Presentation with Content drives semantic ambiguity `w1 = 1 -> w2 = 0`, whereas dropping odd branch `2x + 1` collapses $\\{-1, +1\\}$ onto `1` (`0` separation)",
        ),
        (
            "w3",
            witness_sigs[2][1],
            "ISO 80000-2 (Typography)",
            "Upright roman operator $\\mathrm{d}x$ vs. *italic* product $d x$",
            "Simultaneous operator-posture drift and operand shift generate exact bilinear transport defect $2 L N = 2$ (`Np = 4` vs. additive `k + T(N) = 2`, gap `w3 = 2`)",
        ),
        (
            "w4",
            witness_sigs[3][1],
            "ISO 80000-2 (Typography)",
            "Font-stripped ASCII projection `(glyph, posture) -> glyph`",
            "Embedding styled tokens into unstyled 1D ASCII hides a `1`-dimensional adjoint posture/unit kernel (`w4 = 1`, e.g., upright $\\mathrm{e}$ vs. italic charge $e$)",
        ),
        (
            "w5",
            witness_sigs[4][1],
            "ISO/IEC 19775 (X3D)",
            "2D `<Viewpoint>` frustum occlusion & loop metric feasibility",
            "Algebraic 1-cocycle $\\delta_{ij} + \\delta_{jk} + \\delta_{ki} = 0$ closes around a triangle while edge length `11 > 1` violates metric triangle inequality by `w5 = 10`",
        ),
        (
            "w6",
            witness_sigs[5][1],
            "ISO 10303 (STEP B-Rep)",
            "Ordered `[ A \\| B \\| C ]` datum frame & disjunctive route `(P or Q_0) -> R`",
            "Disjunctive compatibility admits `w6 = 3` distinct route rows (`(1,0), (0,1), (1,1)`), requiring sequential 3-datum `[A \\| B \\| C]` intersection on the same solid occurrence",
        ),
    )

    w_table_rows = [
        f"| **`{wid} = {wval}`** | `{std_name}` | {locus} | {desc} |"
        for wid, wval, std_name, locus, desc in witness_rows_meta
    ]

    sec_witness_body = "\n".join(
        [
            "The six machine-verified integer tomography witnesses **`(w1, w2, w3, w4, w5, w6) = (1, 0, 2, 1, 10, 3)`** bridge finite PRCT cocycle identities directly to concrete failure modes across the four international technical standards whenever a required domain hypothesis is omitted:",
            "",
            "| Witness Value | Standard Bridge | Concrete Syntactic / Geometric Locus | Missing-Hypothesis Defect & Resolution Law |",
            "|---|---|---|---|",
            *w_table_rows,
        ]
    )

    # Live-verify n-Hop Schreier Projective-Line Zipper, 192 = 16 x 12 Equipartition,
    # Co-Rank-1 Parity Membrane ({0,3,5,6} vs {1,2,4,7}), and (7, 93, 120) Disjoint Spheres:
    # Evaluation Order: When composing multi-hop displacements d_1, ..., d_n across [2^r - 1, 2^r - 1 - r, 3],
    # accumulate the running syndrome S_{i-1} = s_1 ^ ... ^ s_{i-1} FIRST before folding hop s_i into the
    # Schreier 2-cocycle kappa_r(S_{i-1}, s_i) = ell_r(S_{i-1}) ^ ell_r(s_i) ^ ell_r(S_{i-1} ^ s_i).
    # Swapping order by summing local decoded codewords c_i without kappa_r(S_{i-1}, s_i) drops a weight-3
    # Fano-line codeword in ker(H_r) whenever S_{i-1} != 0, s_i != 0, and S_{i-1} != s_i (21 pairs at r = 3).
    # Minimal Interface: Across hop boundaries, two subsystems need exchange ONLY the r-bit running
    # syndrome S_{i-1} and codeword accumulator c_acc (zero full ambient history required).
    def _syn_r(word: int, r_dim: int) -> int:
        n_len = (1 << r_dim) - 1
        acc = 0
        for pos in range(n_len):
            if (word >> pos) & 1:
                acc ^= (pos + 1)
        return acc

    def _ell_r(syn: int) -> int:
        return 0 if syn == 0 else (1 << (syn - 1))

    def _kappa_r(s_a: int, s_b: int) -> int:
        return _ell_r(s_a) ^ _ell_r(s_b) ^ _ell_r(s_a ^ s_b)

    assoc_triples_checked = 0
    for r_dim in range(1, 5):
        q_sz = 1 << r_dim
        for s_a in range(q_sz):
            for s_b in range(q_sz):
                kab = _kappa_r(s_a, s_b)
                assert _syn_r(kab, r_dim) == 0
                for s_c in range(q_sz):
                    lhs_z = kab ^ _kappa_r(s_a ^ s_b, s_c)
                    rhs_z = _kappa_r(s_b, s_c) ^ _kappa_r(s_a, s_b ^ s_c)
                    assert lhs_z == rhs_z
                    assoc_triples_checked += 1
    assert assoc_triples_checked == 4680  # 8 + 64 + 512 + 4096 = 4680

    syndrome_pairs_checked = 0
    single_bit_probes = 0
    zipper_rows: list[str] = []
    for r_dim in range(1, 7):
        n_len = (1 << r_dim) - 1
        k_dim = n_len - r_dim
        q_sz = 1 << r_dim
        fano_nonzero = 0
        for s_a in range(q_sz):
            for s_b in range(q_sz):
                kv = _kappa_r(s_a, s_b)
                assert _syn_r(kv, r_dim) == 0
                assert _popcount(kv) in (0, 3)
                if kv != 0:
                    fano_nonzero += 1
                syndrome_pairs_checked += 1
        assert _syn_r(0, r_dim) == 0
        single_bit_probes += 1  # zero-displacement origin probe + n_len single-bit probes = 2^r
        for pos in range(n_len):
            assert _syn_r(1 << pos, r_dim) == pos + 1
            single_bit_probes += 1
        tot_syn_wt = r_dim * (1 << (n_len - 1))
        zipper_rows.append(
            f"| `{r_dim}` | `[{n_len}, {k_dim}, 3]` | `{q_sz * q_sz}` | **`{fano_nonzero}`** | "
            f"`{tot_syn_wt}` (`{1 << k_dim} x {r_dim * (1 << (r_dim - 1))}`) |"
        )
    assert syndrome_pairs_checked == 5460  # 4 + 16 + 64 + 256 + 1024 + 4096 = 5460
    assert single_bit_probes == 126  # 2 + 4 + 8 + 16 + 32 + 64 = 126 coset-leader probes (6 zero + 120 unit)

    # Verify r = 3 basin equipartition 192 = 16 x 12, parity membrane, and (7, 93, 120) spheres:
    basin_syn_wt: dict[int, int] = {}
    for w7 in range(128):
        s3 = _syn_r(w7, 3)
        cw3 = w7 ^ _ell_r(s3)
        basin_syn_wt[cw3] = basin_syn_wt.get(cw3, 0) + _popcount(s3)
    assert len(basin_syn_wt) == 16 and all(v == 12 for v in basin_syn_wt.values())
    assert sum(basin_syn_wt.values()) == 192

    even_membrane = tuple(s for s in range(8) if _popcount(s) % 2 == 0)
    odd_membrane = tuple(s for s in range(8) if _popcount(s) % 2 == 1)
    assert even_membrane == (0, 3, 5, 6) and odd_membrane == (1, 2, 4, 7)

    # In the permuted [7,4,3] parity check H_tri = (0x2E, 0x55, 0x66),
    # (7, 93, 120) have pairwise Hamming distances (7, 4, 3) >= 3 and pack 3 x 8 = 24 disjoint radius-1 states:
    def _syn_tri(w7: int) -> int:
        return (
            (_popcount(w7 & 0x2E) & 1)
            | ((_popcount(w7 & 0x55) & 1) << 1)
            | ((_popcount(w7 & 0x66) & 1) << 2)
        )

    triad_centers = (7, 93, 120)
    assert all(_syn_tri(c) == 0 for c in triad_centers)
    assert (7 ^ 120) == 0x7F and (7 ^ 93 ^ 120) == 34
    assert (_popcount(7 ^ 120), _popcount(7 ^ 93), _popcount(93 ^ 120)) == (7, 4, 3)
    triad_balls: set[int] = set()
    for c_center in triad_centers:
        ball = {c_center} | {c_center ^ (1 << b) for b in range(7)}
        assert len(ball) == 8 and triad_balls.isdisjoint(ball)
        triad_balls |= ball
    assert len(triad_balls) == 24

    sec_zipper_body = "\n".join(
        [
            "Across the binary Hamming tower $[2^r - 1,\\, 2^r - 1 - r,\\, 3]$ ($r \\ge 1$) with parity check $H_r : \\mathbb{F}_2^{2^r-1} \\twoheadrightarrow \\mathbb{F}_2^r$ and nonlinear minimum-weight coset-leader section $\\ell_r(0) = 0,\\; \\ell_r(s) = e_s$ ($s \\in \\{1, \\dots, 2^r - 1\\}$), composing $n$ sequential displacements $d_1, \\dots, d_n$ with local splits $d_i = c_i \\oplus \\ell_r(s_i)$ ($c_i \\in \\ker H_r,\\; s_i = H_r(d_i)$) satisfies the **$n$-Hop Schreier Projective-Line Zipper**:",
            "",
            "$$\\kappa_r(s, t) = \\ell_r(s) \\oplus \\ell_r(t) \\oplus \\ell_r(s \\oplus t) \\in \\ker H_r, \\qquad c_{\\mathrm{total}} = \\bigoplus_{i=1}^n c_i \\;\\oplus\\; \\bigoplus_{i=1}^n \\kappa_r(S_{i-1}, s_i), \\qquad S_i = \\bigoplus_{j=1}^i s_j.$$",
            "",
            "- **Associative 2-Cocycle Closure (`4,680 / 4,680` Triples & `5,460 / 5,460` Pairs)**: Whenever $s \\ne 0,\\; t \\ne 0,$ and $s \\ne t$, $\\kappa_r(s, t) = e_s \\oplus e_t \\oplus e_{s \\oplus t}$ is the unique weight-`3` projective line in $\\mathrm{PG}(r-1, 2)$ through $(s, t, s \\oplus t)$, satisfying the Schreier 2-cocycle identity $\\kappa_r(a, b) \\oplus \\kappa_r(a \\oplus b, c) = \\kappa_r(b, c) \\oplus \\kappa_r(a, b \\oplus c)$ across all **`4,680 / 4,680`** syndrome triples for $r = 1..4$ (`8 + 64 + 512 + 4,096 = 4,680`) and landing in $\\ker H_r$ across all **`5,460 / 5,460`** syndrome pairs and **`126 / 126`** coset-leader probes (`6` zero + `120` single-bit displacements) for $r = 1..6$.",
            "- **Syndrome-Weight Equipartition (`192 = 16 x 12` at $r = 3$)**: Summing syndrome Hamming weights across all $2^{2^r - 1}$ ambient words yields $\\sum_{v} \\mathrm{wt}(H_r v) = r \\cdot 2^{2^r - 2}$. At $r = 3$ (`[7, 4, 3]`, 8-seat / 7-axis neighbor-syndrome total `192`), every one of the `16` disjoint 8-state Hamming basins carries the identical syndrome-bit weight $0 + 3\\cdot 1 + 3\\cdot 2 + 1\\cdot 3 = 12$, partitioning total syndrome weight as **`192 = 16 x 12`**.",
            "- **Co-Rank-1 Parity Membrane (`{0, 3, 5, 6}` vs. `{1, 2, 4, 7}`)**: In $\\mathbb{F}_2^3$, syndromes split along parity functional $\\pi(s) = \\mathrm{wt}(s) \\bmod 2$ into the 4-element even-weight Klein-four hyperplane $\\{0, 3, 5, 6\\} < \\mathbb{F}_2^3$ ($3 \\oplus 5 = 6$) and its odd-weight affine coset $\\{1, 2, 4, 7\\}$ (basis unit syndromes $1, 2, 4$ plus apex $7 = 1 \\oplus 2 \\oplus 4$).",
            "- **Three-Body `(7, 93, 120)` Disjoint Radius-1 Sphere Packing (`24` States)**: Under the `[7, 4, 3]` parity check $(0\\mathrm{x}2\\mathrm{E},\\, 0\\mathrm{x}55,\\, 0\\mathrm{x}66)$, the three centers $7 = \\mathtt{0b0000111}$, $93 = \\mathtt{0b1011101}$, and $120 = \\mathtt{0b1111000}$ satisfy $7 \\oplus 120 = \\mathtt{0x7F}$ (antipodal complement, distance `7`) and pairwise Hamming distances **`(7, 4, 3) >= 3`** (`wt(7 ^ 120) = 7`, `wt(7 ^ 93) = 4`, `wt(93 ^ 120) = 3`), so their closed radius-1 Hamming balls pack **$3 \\times 8 = 24$ pairwise disjoint states** inside $\\mathbb{F}_2^7$ (`7 ^ 93 ^ 120 = 34 = 0b0100010`).",
            "- **Evaluation Precedence (`evaluation order`) & Minimal Interface (`minimal interface`)**: Accumulate the running syndrome $S_{i-1} = \\bigoplus_{j < i} s_j$ **first** before folding step $s_i$ through $\\kappa_r(S_{i-1}, s_i)$; summing local codewords $c_i$ before adding $\\kappa_r(S_{i-1}, s_i)$ incurs an exact weight-`3` Fano-line swap defect on all $(2^r - 1)(2^r - 2)$ non-collinear nonzero syndrome pairs (`42` ordered / `21` unordered pairs at $r = 3$). Lossless hop composition requires passing **only** the `(r + k)`-bit pair $(S_{i-1}, c_{\\mathrm{acc}})$ across the boundary.",
            "",
            "| Check Rank $r$ | Hamming Code $[n_r, k_r, 3]$ | Syndrome Pairs $2^{2r}$ | Nonzero Weight-3 Fano Zippers | Total Syndrome Weight $r \\cdot 2^{n_r - 1}$ (`Basins x Per-Basin`) |",
            "|---:|---|---:|---:|---|",
            *zipper_rows,
        ]
    )

    return [
        ("Four-Cell Disagreement-Signature Contingency Atlas (Sigma in {empty, {1}, {0}, {0,1}})", sec_contingency_body),
        ("Cross-Domain Tomography Witnesses (w1..w6 = 1, 0, 2, 1, 10, 3)", sec_witness_body),
        ("Multi-Hop Schreier Projective-Line Zipper, Syndrome-Weight Equipartition & Parity Membrane", sec_zipper_body),
    ]


def _bespoke_concept_4096_sections(
    ax_mod: Any,
    scene_cache: dict[str, dict[str, Any]],
    greek_op_cache: dict[str, dict[str, Any]],
    num_duel3_mod: Any,
) -> list[tuple[str, str]]:
    """Live-verify the 4096 = 16^3 = 256 x 16B Syndrome-Masked Bit-Selective Shared-Page Routing,
    192 = 16 x 12 basin syndrome-weight equipartition, and (7, 93, 120) 24-state sphere packing."""
    del ax_mod, scene_cache, greek_op_cache, num_duel3_mod

    # Evaluation Order: Compute syndrome syn = H(delta) and coset leader aft = ell(syn) FIRST,
    # decompose un = delta ^ aft in ker(H), and address slot (0x0YX0 | (un << 4)) BEFORE executing
    # bit-selective merge `(slot & ~aft) | (src & aft)`. Writing a whole byte before masking by `aft`
    # overwrites 7 - wt(aft) untouched peer bits in the shared 16-byte slot.
    # Minimal Interface: Each 16-byte slot (0x000..0xFF0, 256 * 16B = 4096B) exposes a 4-bit codeword
    # address nibble `un` and 7-bit coset-leader mask `aft`, touching 0 bits at equilibrium (`syn == 0`).
    def _syn_std(w7: int) -> int:
        s = 0
        for b in range(7):
            if (w7 >> b) & 1:
                s ^= (b + 1)
        return s

    def _lead_std(s: int) -> int:
        return 0 if s == 0 else (1 << (s - 1))

    # Verify 256 x 16B = 4096B slot addressing and bit-selective coset-leader merge across all 128 deltas:
    page_slots = [idx << 4 for idx in range(256)]
    assert page_slots[0] == 0x000 and page_slots[-1] == 0xFF0 and len(page_slots) * 16 == 4096

    codewords_743 = sorted(w for w in range(128) if _syn_std(w) == 0)
    assert len(codewords_743) == 16
    cw_to_nibble = {cw: idx for idx, cw in enumerate(codewords_743)}

    zero_touch_cnt = 0
    unit_touch_cnt = 0
    for delta in range(128):
        syn = _syn_std(delta)
        aft = _lead_std(syn)
        un = delta ^ aft
        assert un in cw_to_nibble
        nib = cw_to_nibble[un]
        slot_addr = (0x0A << 8) | (nib << 4)
        assert 0x000 <= slot_addr <= 0xFF0 and (slot_addr & 0xF) == 0
        # Bit-selective merge preserves all bits outside `aft` identically:
        prior_slot = 0x5A
        src_word = 0x3C
        merged = (prior_slot & (~aft & 0x7F)) | (src_word & aft)
        assert (merged & (~aft & 0x7F)) == (prior_slot & (~aft & 0x7F))
        assert (merged & aft) == (src_word & aft)
        if syn == 0:
            assert aft == 0 and merged == prior_slot
            zero_touch_cnt += 1
        else:
            assert _popcount(aft) == 1
            unit_touch_cnt += 1
    assert (zero_touch_cnt, unit_touch_cnt) == (16, 112)

    body = "\n".join(
        [
            "Beyond the five algebraic `4096` specimen theorems (`16^3` linear $H$-sections, `2^12` Formal Concept closures, `16 x 256` `[8,4,4]` coset-byte cells, `16^3` 3-lens benches / `64^2` Core-ASCII pairs, and `lcm(3, 4, 6) = 12`), $4096 = 2^{12}$ realizes an exact **Shared-Page Bit-Selective Routing Geometry** uniting `16 x 16 x 16 = 4,096` triadic states with `256 x 16 = 4,096` bytes:",
            "",
            "$$4096 \\;=\\; 16_{\\mathrm{FOR}} \\times 16_{\\mathrm{AFT}} \\times 16_{\\mathrm{UN}} \\;=\\; 16_{\\text{cosets}} \\times 256_{\\text{bytes}} \\;=\\; 256_{\\text{slots}} \\times 16\\,\\mathrm{B}, \\qquad \\mathrm{addr}(Y, \\mathrm{un}) = \\mathtt{0x0}Y\\,\\mathrm{nib}(\\mathrm{un})\\mathtt{0} \\in [\\mathtt{0x000}, \\mathtt{0xFF0}].$$",
            "",
            "- **Syndrome-Masked Bit-Selective Merge (`16` Zero-Touch Equilibrium Words + `112` Single-Bit Leader Writes = `128`)**: Every 7-bit state transition $\\delta \\in \\mathbb{F}_2^7$ splits via $s = H(\\delta) \\in \\mathbb{F}_2^3$ into its minimum-weight coset-leader mask $\\mathrm{aft} = \\ell(s)$ ($\\mathrm{wt}(\\mathrm{aft}) \\in \\{0, 1\\}$) and its syndrome-free codeword center $\\mathrm{un} = \\delta \\oplus \\mathrm{aft} \\in \\ker H$ (`16` codewords indexed by nibble `0x0..0xF`). Addressing the 16-byte slot $\\mathtt{0x0}Y\\mathrm{X}\\mathtt{0}$ with `X = nib(un)` and updating via bitwise selection",
            "  $$\\mathrm{slot}' \\;=\\; (\\mathrm{slot} \\mathbin{\\&} \\lnot \\mathrm{aft}) \\mathbin{|} (\\mathrm{src} \\mathbin{\\&} \\mathrm{aft})$$",
            "  touches **`0` bits** across all `16` equilibrium codewords ($s = 0 \\implies \\mathrm{aft} = 0,\\; \\mathrm{slot}' = \\mathrm{slot}$) and modifies **only the single displaced coset-leader bit** across all `112` off-codeword states ($s \\ne 0 \\implies \\mathrm{wt}(\\mathrm{aft}) = 1$), leaving the remaining `6` peer bits in the slot untouched.",
            "- **Basin Equipartition (`192 = 16 x 12`), Parity Membrane & Three-Body `(7, 93, 120)` Packing**: Across the `16` Hamming basins of $\\mathbb{F}_2^7$, total syndrome weight splits evenly as **`192 = 16 x 12`** ($r \\cdot 2^{2^r - 2}$ at $r = 3$); syndromes partition along the co-rank-1 parity membrane into even-weight $\\{0, 3, 5, 6\\}$ vs. odd-weight $\\{1, 2, 4, 7\\}$; and the three interrogative centers `(7, 93, 120)` (`7 ^ 120 = 0x7F`, pairwise distances `(7, 4, 3) >= 3`, `7 ^ 93 ^ 120 = 34`) pack **`3 x 8 = 24`** pairwise disjoint radius-1 states while multi-hop trajectories compose via the Schreier projective-line zipper $\\kappa_r(s, t) = \\ell_r(s) \\oplus \\ell_r(t) \\oplus \\ell_r(s \\oplus t)$ (`4,680 / 4,680` associator triples across $r = 1..4$).",
            "- **Evaluation Precedence (`evaluation order`) & Minimal Interface (`minimal interface`)**: Extract $(s,\\, \\mathrm{aft},\\, \\mathrm{un}) = (H(\\delta),\\, \\ell(H(\\delta)),\\, \\delta \\oplus \\ell(H(\\delta)))$ **first** to route the 16-byte slot nibble `nib(un)` **before** applying the bit-selective mask `aft`; writing unmasked `src` bytes before isolating `aft` clobbers `7 - wt(aft)` concurrent peer bits. The minimal lossless channel interface is the `(4-bit un nibble, 3-bit syndrome s)` pair (`7` bits total).",
        ]
    )
    return [("Syndrome-Masked 4096-Byte Shared-Page Routing (256 x 16B), 192 = 16 x 12 Equipartition & Three-Body Spheres", body)]


def _bespoke_concept_log_sections(
    ax_mod: Any,
    scene_cache: dict[str, dict[str, Any]],
    greek_op_cache: dict[str, dict[str, Any]],
    num_duel3_mod: Any,
) -> list[tuple[str, str]]:
    """Live-verify the 7-axis SI dimensional lattice (s, m, kg, A, K, mol, cd) and exact unimodular
    Planck-constant elimination 15 * sigma_SB * e^4 * m_e * c = 16 * pi^5 * k_B^4 * eps_0^2 * R_inf."""
    del ax_mod, scene_cache, greek_op_cache, num_duel3_mod
    from fractions import Fraction
    import math

    # SI base exponent vectors in Z^7 ordered as (s, m, kg, A, K, mol, cd):
    # Evaluation Order: Project physical constants onto the 7-axis SI exponent lattice Z^7 via log
    # FIRST to compute exact integer nullvectors in ker(D) BEFORE evaluating floating-point ratios;
    # numerically fitting powers before integer lattice reduction conflates irrational pi^5 prefactors
    # with dimensional exponents.
    # Minimal Interface: Five mechanical/electromagnetic/thermal SI axes (s, m, kg, A, K) suffice to
    # close the 7-constant Stefan-Boltzmann / Rydberg loop, leaving (mol, cd) orthogonal (zero exponents).
    si_dims: dict[str, tuple[int, ...]] = {
        "sigma_SB": (-3, 0, 1, 0, -4, 0, 0),   # W m^-2 K^-4 = kg s^-3 K^-4
        "e":        (1, 0, 0, 1, 0, 0, 0),     # A s
        "m_e":      (0, 0, 1, 0, 0, 0, 0),     # kg
        "c":        (-1, 1, 0, 0, 0, 0, 0),    # m s^-1
        "k_B":      (-2, 2, 1, 0, -1, 0, 0),   # kg m^2 s^-2 K^-1
        "eps_0":    (4, -3, -1, 2, 0, 0, 0),   # A^2 s^4 kg^-1 m^-3
        "R_inf":    (0, -1, 0, 0, 0, 0, 0),    # m^-1
        "h":        (-1, 2, 1, 0, 0, 0, 0),    # J s = kg m^2 s^-1
    }
    # Verify exact integer exponent balance of (sigma_SB)^1 * e^4 * m_e^1 * c^1 * k_B^-4 * eps_0^-2 * R_inf^-1:
    exponents = {
        "sigma_SB": 1,
        "e": 4,
        "m_e": 1,
        "c": 1,
        "k_B": -4,
        "eps_0": -2,
        "R_inf": -1,
    }
    for axis_idx in range(7):
        net_exp = sum(mult * si_dims[name][axis_idx] for name, mult in exponents.items())
        assert net_exp == 0
    # Verify exact rational h-power cancellation: sigma_SB ~ k_B^4 / (h^3 c^2) has h^-3,
    # while eps_0^2 * R_inf ~ eps_0^2 * (m_e e^4 / (eps_0^2 h^3 c)) = m_e e^4 / (h^3 c) also has h^-3.
    # Prefactor check: sigma_SB = (2 * pi^5 * k_B^4) / (15 * h^3 * c^2) and R_inf = (m_e * e^4) / (8 * eps_0^2 * h^3 * c)
    # => sigma_SB / R_inf = (2 * pi^5 / 15) / (1 / 8) * (k_B^4 * eps_0^2) / (m_e * e^4 * c) = (16 / 15) * pi^5 * ...
    prefactor_ratio = Fraction(2, 15) / Fraction(1, 8)
    assert prefactor_ratio == Fraction(16, 15)
    assert math.isclose(15.0 * (2.0 * math.pi**5 / 15.0), 16.0 * math.pi**5 * (1.0 / 8.0), rel_tol=1e-15)

    body = "\n".join(
        [
            "Logarithmic coordinates linearize multiplicative power laws over the **7-axis SI base-unit lattice** $\\mathbb{Z}^7$ indexed by $(\\mathrm{s}, \\mathrm{m}, \\mathrm{kg}, \\mathrm{A}, \\mathrm{K}, \\mathrm{mol}, \\mathrm{cd})$. Writing each constant's dimension vector in $\\mathbb{Z}^7$ turns Planck-constant elimination across thermal radiation ($\\sigma_{\\mathrm{SB}} = \\frac{2\\pi^5 k_{\\mathrm{B}}^4}{15 h^3 c^2}$) and atomic spectroscopy ($R_\\infty = \\frac{m_{\\mathrm{e}} e^4}{8\\varepsilon_0^2 h^3 c}$) into an exact integer kernel computation:",
            "",
            "$$15\\,\\sigma_{\\mathrm{SB}}\\,e^4\\,m_{\\mathrm{e}}\\,c \\;=\\; 16\\,\\pi^5\\,k_{\\mathrm{B}}^4\\,\\varepsilon_0^2\\,R_\\infty, \\qquad \\mathbf{d}(\\sigma_{\\mathrm{SB}}) + 4\\mathbf{d}(e) + \\mathbf{d}(m_{\\mathrm{e}}) + \\mathbf{d}(c) - 4\\mathbf{d}(k_{\\mathrm{B}}) - 2\\mathbf{d}(\\varepsilon_0) - \\mathbf{d}(R_\\infty) = \\mathbf{0} \\in \\mathbb{Z}^7.$$",
            "",
            "| Constant | Defining Formula / SI Role | Exponent Vector $(\\mathrm{s}, \\mathrm{m}, \\mathrm{kg}, \\mathrm{A}, \\mathrm{K}, \\mathrm{mol}, \\mathrm{cd}) \\in \\mathbb{Z}^7$ | $h$-Power | Unimodular Loop Weight |",
            "|---|---|---|---:|---:|",
            "| $\\sigma_{\\mathrm{SB}}$ | $\\frac{2\\pi^5 k_{\\mathrm{B}}^4}{15 h^3 c^2}$ (Stefan–Boltzmann) | `(-3, 0, 1, 0, -4, 0, 0)` | $-3$ | **`+1`** |",
            "| $e$ | Elementary charge (2019 SI exact) | `(1, 0, 0, 1, 0, 0, 0)` | $0$ | **`+4`** |",
            "| $m_{\\mathrm{e}}$ | Electron rest mass | `(0, 0, 1, 0, 0, 0, 0)` | $0$ | **`+1`** |",
            "| $c$ | Vacuum light speed (2019 SI exact) | `(-1, 1, 0, 0, 0, 0, 0)` | $0$ | **`+1`** |",
            "| $k_{\\mathrm{B}}$ | Boltzmann constant (2019 SI exact) | `(-2, 2, 1, 0, -1, 0, 0)` | $0$ | **`-4`** |",
            "| $\\varepsilon_0$ | Vacuum electric permittivity | `(4, -3, -1, 2, 0, 0, 0)` | $0$ | **`-2`** |",
            "| $R_\\infty$ | $\\frac{m_{\\mathrm{e}} e^4}{8\\varepsilon_0^2 h^3 c}$ (Rydberg constant) | `(0, -1, 0, 0, 0, 0, 0)` | $-3$ | **`-1`** |",
            "",
            "- **Evaluation Precedence (`evaluation order`) & Minimal Interface (`minimal interface`)**: Map constants via $\\log$ onto the exact integer exponent lattice $\\mathbb{Z}^7$ **first** to isolate the primitive integer kernel vector `(1, 4, 1, 1, -4, -2, -1)` eliminating $h^{-3}$ **before** evaluating transcendental prefactors $\\frac{2\\pi^5/15}{1/8} = \\frac{16\\pi^5}{15}$; floating-point regression prior to integer kernel projection cannot separate exact unimodular integer powers from $\\pi^5$. Only the `5` active mechanical-electromagnetic-thermal axes $(\\mathrm{s}, \\mathrm{m}, \\mathrm{kg}, \\mathrm{A}, \\mathrm{K})$ participate (`mol` and `cd` sit in the orthogonal zero fiber).",
        ]
    )
    return [("Seven-Axis SI Dimensional Lattice & Unimodular Planck-Elimination Loop", body)]


def _bespoke_concept_equipoise_sections(
    ax_mod: Any,
    scene_cache: dict[str, dict[str, Any]],
    greek_op_cache: dict[str, dict[str, Any]],
    num_duel3_mod: Any,
) -> list[tuple[str, str]]:
    """Render the bespoke Zero-Net-Mass Affine Run Couple, Scale-Symmetric & Dual-Face Equipoise
    Additions, Calibrated H-Field Convolutions, and Lifted 5-Tuple Nines-Complement sections."""
    del ax_mod, scene_cache, greek_op_cache, num_duel3_mod
    from collections import Counter
    from fractions import Fraction
    import itertools
    import math

    # Evaluation Order:
    # (1) Scale-symmetric floor form: multiply x_0 (or x_L) by mu FIRST, take floor((mu * x_0) / W),
    #     and subtract floor(C / W) NEXT (`Delta = floor(mu*x_0 / W) - floor(C / W)`). Taking floor(x_0 / W)
    #     first drops sub-scale lever accumulation whenever 0 < u < W, incurring swap defect
    #     `floor(mu * u / W) - floor(C / W) != 0`.
    # (2) Lifted 5-tuple nines-complement involution: lift digit tuple A to the coupled 5-tuple
    #     (S, U, A, c, z) via cyclic carry coboundary U_j = A_j + 10*c_j - c_{(j+1) mod 6} FIRST before
    #     reflecting J(S, U, A, c, z) = (Omega \ S, 27 - U, 9 - A, 2 - c, 1 - z); naive scalar reflection
    #     27 - U_j on digits alone fails because (9 - A_j) + 10*(2 - c_j) - (2 - c_{j+1}) = 27 - U_j
    #     requires simultaneous reflection of carries 2 - c_j.
    # Minimal Interface:
    # - Across any interior run cut r = a b, the minimal lossless interface is the pair of integer carries
    #   (eta, xi) = (u_r // W_a, v_r // M_b) meeting at the single shared seam v_a + M_a*eta = u_b + W_b*xi;
    #   for r = 1 s (Whole/Sub tree step), the minimal interface is the single ternary carry xi in {0, 1, 2}.
    small_l_rows: list[str] = []
    for length_l in range(1, 9):
        w_val = 1 << length_l
        sum_mu = 0
        sum_c = 0
        pos_cnt = 0
        neg_cnt = 0
        eq_witnesses: list[str] = []
        for vec in itertools.product((0, 1), repeat=length_l):
            w_s, m_s, u_s, v_s, c_s = _compute_affine_run_class(vec)
            assert w_s == w_val
            mu_s = w_s - m_s
            delta_s = u_s - v_s
            assert c_s == w_s * v_s - m_s * u_s == mu_s * u_s - w_s * delta_s == mu_s * v_s - m_s * delta_s
            assert (delta_s == 0) == (c_s == mu_s * u_s)
            # Addition 1: Scale-Symmetric Count Form on both scales (W and M) and arbitrary q >= 0:
            for q_step in (0, 1, 3):
                x0_q = u_s + w_s * q_step
                xl_q = v_s + m_s * q_step
                d_q = x0_q - xl_q
                assert d_q == (mu_s * x0_q) // w_s - (c_s // w_s)
                assert d_q == (mu_s * xl_q) // m_s - (c_s // m_s)
                assert u_s == (w_s * v_s) // m_s - (c_s // m_s)
            # Addition 2: Shared Mass Across Positive and Negative Faces:
            u_bar = w_s - 1 - u_s
            v_bar = m_s - 1 - v_s
            delta_bar = u_bar - v_bar
            z_off = c_s + mu_s
            assert delta_s + delta_bar == mu_s
            assert z_off == m_s * u_bar - w_s * v_bar
            assert w_s * delta_s == mu_s * u_s - c_s
            assert w_s * delta_bar == mu_s * u_bar + z_off
            if mu_s > 0:
                assert delta_bar > 0
            sum_mu += mu_s
            sum_c += c_s
            if mu_s > 0:
                pos_cnt += 1
            elif mu_s < 0:
                neg_cnt += 1
            if delta_s == 0:
                bits_s = "".join(str(b) for b in vec)
                eq_witnesses.append(f"`{bits_s}` (`u=v={u_s}, C={c_s}, mu={mu_s}`)")
        assert sum_mu == 0
        assert sum_c == length_l * (4 ** (length_l - 1))
        if length_l <= 4:
            eq_str = "; ".join(eq_witnesses)
            small_l_rows.append(
                f"| `{length_l}` | `{1 << length_l}` | `{w_val}` | `{4 ** length_l}` | "
                f"**`{sum_mu}`** (`+{pos_cnt} / -{neg_cnt}`) | **`{sum_c}`** (`{length_l} * 4^{length_l - 1}`) | {eq_str} |"
            )

    w7 = _compute_affine_run_class((1, 1, 1, 0, 1, 0, 0))
    assert w7 == (128, 81, 7, 5, 73)

    # Addition 3: Dual-Face Bend Ratios P (odd steps on x) and P_bar (even steps on ~x = -1 - x):
    for sample_vec in ((1, 1, 1, 0, 1, 0, 0), (1, 1, 0, 1, 0, 0, 0), (1, 0, 1, 1, 0, 0, 0)):
        ws_b, ms_b, us_b, vs_b, cs_b = _compute_affine_run_class(sample_vec)
        x0_pos = us_b
        assert x0_pos > 0 and x0_pos % ws_b == us_b
        p_prod = Fraction(1, 1)
        p_bar_prod = Fraction(1, 1)
        cur_x = x0_pos
        for bit_b in sample_vec:
            assert (cur_x & 1) == bit_b
            tilde_x = -1 - cur_x  # ~x_j = -1 - x_j
            if bit_b == 1:
                p_prod *= Fraction(3 * cur_x + 1, 3 * cur_x)
                cur_x = (3 * cur_x + 1) >> 1
            else:
                p_bar_prod *= Fraction(tilde_x - 1, tilde_x)
                cur_x = cur_x >> 1
        assert Fraction(ws_b * cur_x, 1) == Fraction(ms_b * x0_pos, 1) * p_prod
        assert Fraction(cs_b, 1) == Fraction(ms_b * x0_pos, 1) * (p_prod - 1)
        # Check negative-face trajectory starting at x0_neg = -(u_bar + 1) so ~x0_neg = u_bar:
        u_bar_b = ws_b - 1 - us_b
        v_bar_b = ms_b - 1 - vs_b
        z_b = cs_b + (ws_b - ms_b)
        if u_bar_b > 0:
            cur_neg = -1 - u_bar_b
            p_bar_neg = Fraction(1, 1)
            for bit_b in sample_vec:
                tx = -1 - cur_neg  # positive complement ~x_j >= 1 on nontrivial negative orbit
                if (cur_neg & 1) == 1:
                    cur_neg = (3 * cur_neg + 1) >> 1
                else:
                    p_bar_neg *= Fraction(tx - 1, tx)
                    cur_neg = cur_neg >> 1
            assert -1 - cur_neg == v_bar_b
            assert Fraction(ws_b * (-1 - cur_neg), 1) == Fraction(ms_b * u_bar_b, 1) * p_bar_neg
            assert Fraction(z_b, 1) == -Fraction(ms_b * u_bar_b, 1) * (p_bar_neg - 1)

    # Addition 4: Negative-Face Staircase Bound records (1,0), (3,4), (11,26), (19,218), (84,6142), (569,81062):
    def _staircase_sum_exact(m_len: int, k_odd: int) -> int:
        tot_s = 0
        pow3_i = 1
        pow3_tail = 3 ** (k_odd - 1)
        for idx_i in range(k_odd):
            fl_ilog2_3 = pow3_i.bit_length() - 1
            exp2 = min(fl_ilog2_3, m_len - 1 - k_odd + idx_i)
            tot_s += (1 << exp2) * pow3_tail
            pow3_i *= 3
            if idx_i + 1 < k_odd:
                pow3_tail //= 3
        return tot_s

    staircase_records: list[tuple[int, int]] = []
    best_floor_w = -1
    for len_neg in range(1, 580):
        k_min = max(1, int(len_neg * math.log(2.0) / math.log(3.0)))
        while 3 ** k_min <= (1 << len_neg):
            k_min += 1
        while k_min > 1 and 3 ** (k_min - 1) > (1 << len_neg):
            k_min -= 1
        denom_neg = (3 ** k_min) - (1 << len_neg)
        fl_w = _staircase_sum_exact(len_neg + 1, k_min) // denom_neg - 1
        if fl_w > best_floor_w:
            best_floor_w = fl_w
            staircase_records.append((len_neg, fl_w))
    assert staircase_records == [(1, 0), (3, 4), (11, 26), (19, 218), (84, 6142), (569, 81062)]

    # Enumerate all 789 first crossings for 3 <= m <= 16 to live-verify Additions 1, 6, and 7:
    fcs_le16: list[tuple[int, ...]] = []
    fc_stack: list[tuple[tuple[int, ...], int, int]] = [((1,), 2, 3)]
    while fc_stack:
        pref_v, wc_v, mc_v = fc_stack.pop()
        if len(pref_v) < 16:
            for bit_n in (1, 0):
                nxt_v = pref_v + (bit_n,)
                nw_v = wc_v << 1
                nm_v = mc_v * 3 if bit_n == 1 else mc_v
                if nw_v > nm_v:
                    if len(nxt_v) >= 3:
                        fcs_le16.append(nxt_v)
                else:
                    fc_stack.append((nxt_v, nw_v, nm_v))
    assert len(fcs_le16) == 789

    dec16_hist: Counter[int] = Counter()
    fc8_horizon_addrs: list[int] = []
    fc16_by_mid: dict[tuple[int, int], list[tuple[int, ...]]] = {(6, 4): [], (7, 3): [], (8, 2): []}

    for r_fc in fcs_le16:
        # Trace prefix-arrival parity delta_k alongside _compute_affine_run_class:
        u_run = 0
        v_run = 0
        c_run = 0
        w_run = 1
        m_run = 1
        delta_bits: list[int] = []
        for bit_k in r_fc:
            dk = v_run & 1
            delta_bits.append(dk)
            if dk != bit_k:
                u_run += w_run
                v_run += m_run
            v_run = ((3 * v_run + 1) >> 1) if bit_k == 1 else (v_run >> 1)
            if bit_k == 1:
                c_run = 3 * c_run + w_run
                m_run *= 3
            w_run <<= 1
        assert delta_bits[0] == 0
        for pos_k, bit_k in enumerate(r_fc):
            assert (((u_run >> pos_k) & 1) ^ bit_k ^ delta_bits[pos_k]) == 0

        mu_run = w_run - m_run
        d_run = u_run - v_run
        assert (d_run + c_run * pow(w_run, -1, mu_run)) % mu_run == 0
        assert (c_run // w_run) * 3 < sum(r_fc)

        # Addition 6: Whole/Sub Tree Return for r = 1 s:
        s_tail = r_fc[1:]
        w_sub, _, u_sub, v_sub, _ = _compute_affine_run_class(s_tail)
        d_sub = u_sub - v_sub
        t_u_run = (3 * u_run + 1) >> 1
        xi_sub, rem_sub = divmod(t_u_run - u_sub, w_sub)
        assert rem_sub == 0 and xi_sub in (0, 1, 2)
        assert 3 * d_run == 3 * d_sub - (u_sub + 1) + xi_sub * mu_run

        if len(r_fc) == 8:
            assert r_fc[7] == 0 and sum(r_fc[:7]) == 5
            addr3 = 0
            for pos_k in range(7):
                if r_fc[pos_k]:
                    addr3 ^= (7 - pos_k)
            fc8_horizon_addrs.append(addr3)
        elif len(r_fc) == 16:
            dec16_hist[c_run // w_run] += 1
            fc16_by_mid[(sum(r_fc[:8]), sum(r_fc[8:]))].append(r_fc)

    assert sorted(fc8_horizon_addrs) == [1, 2, 3, 4, 5, 6, 7]
    assert dict(dec16_hist) == {0: 20, 1: 438, 2: 18} and sum(dec16_hist.values()) == 476

    def _h8_label(bits8: tuple[int, ...]) -> int:
        par8 = 0
        mom8 = 0
        for idx8, b8 in enumerate(bits8):
            if b8:
                par8 ^= 1
                mom8 ^= (7 - idx8)
        return (par8 << 3) | mom8

    direct_h16: Counter[int] = Counter()
    conv_h16: Counter[int] = Counter()
    expected_mid_factors = {(6, 4): (12, 23, 276), (7, 3): (6, 30, 180), (8, 2): (1, 20, 20)}
    for mid_sp, items16 in fc16_by_mid.items():
        left_set = {x[:8] for x in items16}
        right_set = {x[8:] for x in items16}
        assert (len(left_set), len(right_set), len(items16)) == expected_mid_factors[mid_sp]
        for x in items16:
            direct_h16[_h8_label(x[:8]) ^ _h8_label(x[8:])] += 1
        hl_c = Counter(_h8_label(lx) for lx in left_set)
        hr_c = Counter(_h8_label(rx) for rx in right_set)
        for la, ca in hl_c.items():
            for rb, cb in hr_c.items():
                conv_h16[la ^ rb] += ca * cb
    assert direct_h16 == conv_h16

    # Lifted 5-Tuple Nines-Complement Involution & 999,999 Carry Coboundary Inverse across r/7 (r = 1..6):
    omega_6 = frozenset(range(6))
    for r_num in range(1, 7):
        a_digs = []
        rem_cur = r_num
        for _ in range(6):
            q_d, rem_cur = divmod(10 * rem_cur, 7)
            a_digs.append(q_d)
        a_tup = tuple(a_digs)
        assert sum(a_tup) == 27
        c_tup = tuple((r_num + j_idx) % 3 for j_idx in range(6))
        u_tup = tuple(a_tup[j_idx] + 10 * c_tup[j_idx] - c_tup[(j_idx + 1) % 6] for j_idx in range(6))
        z_tup = tuple((r_num + j_idx) & 1 for j_idx in range(6))
        s_set = frozenset(j_idx for j_idx in range(6) if z_tup[j_idx] == 1)
        for j_idx in range(6):
            num_999 = sum((10 ** (5 - k_idx)) * (u_tup[(j_idx + k_idx) % 6] - a_tup[(j_idx + k_idx) % 6]) for k_idx in range(6))
            c_rec, rem_999 = divmod(num_999, 999999)
            assert rem_999 == 0 and c_rec == c_tup[j_idx]
        s_inv = omega_6 - s_set
        u_inv = tuple(27 - x for x in u_tup)
        a_inv = tuple(9 - x for x in a_tup)
        c_inv = tuple(2 - x for x in c_tup)
        z_inv = tuple(1 - x for x in z_tup)
        for j_idx in range(6):
            assert u_inv[j_idx] == a_inv[j_idx] + 10 * c_inv[j_idx] - c_inv[(j_idx + 1) % 6]
        assert (omega_6 - s_inv) == s_set
        assert tuple(27 - x for x in u_inv) == u_tup
        assert tuple(9 - x for x in a_inv) == a_tup
        assert tuple(2 - x for x in c_inv) == c_tup
        assert tuple(1 - x for x in z_inv) == z_tup

    body = "\n".join(
        [
            "Across binary parity runs of length $L \\ge 1$ under $T(x) = x/2$ (even, bit `0`) and $T(x) = (3x + 1)/2$ (odd, bit `1`), each parity word $v \\in \\{0, 1\\}^L$ of Hamming weight $k = \\mathrm{wt}(v)$ defines an exact integer affine lever:",
            "",
            "$$W = 2^L, \\qquad M(v) = 3^{\\mathrm{wt}(v)}, \\qquad \\mu(v) = W - M(v) = 2^L - 3^{\\mathrm{wt}(v)}, \\qquad W x_L = M(v) x_0 + C(v),$$",
            "",
            "For each parity word $v \\in \\{0, 1\\}^L$, writing $(u, v_{\\mathrm{end}})$ (or simply $(u, v)$ when the word is fixed) for the canonical nonnegative congruence representative $x_0 = u + W q \\mapsto x_L = v_{\\mathrm{end}} + M q$ ($0 \\le u < W$) gives step displacement $\\Delta = u - v_{\\mathrm{end}}$.",
            "",
            "1. **Zero-Net-Mass Pure Couple Law ($\\sum \\mu = 0,\\; \\sum C = L \\cdot 4^{L-1}$)**:",
            "   Summing lever masses across all $2^L$ parity words at rest cancels positive ($2^L > 3^k$) and negative ($2^L < 3^k$) lever masses identically while generating pure positive net torque:",
            "   $$\\sum_{v \\in \\{0,1\\}^L} \\mu(v) = \\sum_{k=0}^L \\binom{L}{k}\\bigl(2^L - 3^k\\bigr) = 2^L \\cdot 2^L - (1 + 3)^L = 4^L - (1 + 3)^L = 0, \\qquad \\sum_{v \\in \\{0,1\\}^L} C(v) = L \\cdot 4^{L-1}.$$",
            "   In mechanics, a force system with zero resultant mass ($\\sum \\mu = 0$) and nonzero resultant moment ($\\sum C = L \\cdot 4^{L-1} > 0$) is an exact **pure couple**.",
            "2. **Three-Rulers Identity & Exact Cycle Equipoise Criterion ($\\Delta = u - v = 0 \\iff C = \\mu u$)**:",
            "   On any fixed parity run with canonical congruence pair $(u, v)$ ($x_0 = u + W q \\mapsto x_L = v + M q$, $\\Delta = u - v$), eliminating $v$ or $u$ across the three coprime scales $(W, M, \\mu)$ gives the **Three-Rulers Identity**:",
            "   $$C = W v - M u = \\mu u - W \\Delta = \\mu v - M \\Delta \\qquad (\\Delta = u - v).$$",
            "   Because $W = 2^L > 0$, a run sits in **exact cycle equipoise** ($\\Delta = u - v = 0$, so the minimal nonnegative start $u$ returns to itself $x_L = u$ at fixed barycenter $c = C/\\mu = u$) **if and only if** $C = \\mu u$ ($C - \\mu u = 0$). Whenever $\\mu > 0$ and $C > 0$, strict trajectory descent ($\\Delta \\ge 1$) holds if and only if $C$ is simultaneously a numerical-semigroup gap of both $\\langle M, \\mu\\rangle$ and $\\langle W, \\mu\\rangle$ (for instance at $L = 7$ on `(1,1,1,0,1,0,0)`, $(W, M, u, v, C) = (128, 81, 7, 5, 73)$ with $\\mu = 47, \\Delta = 2$, and $73 = 128 \\cdot 5 - 81 \\cdot 7 = 47 \\cdot 7 - 128 \\cdot 2 = 47 \\cdot 5 - 81 \\cdot 2$).",
            "3. **All-Splits Return Equation — Uniting Endpoint, Route & Three-Ruler Reader Equipoise**:",
            "   Splitting any parity run $r = a b$ of length $m \\ge 2$ at any interior cut $1 \\le \\lvert a\\rvert < m$ expresses canonical start $u_r = u_a + W_a \\eta$ ($\\eta = \\lfloor u_r / W_a \\rfloor$) in **base $2$ from the low end** and canonical arrival $v_r = v_b + M_b \\xi$ ($\\xi = \\lfloor v_r / M_b \\rfloor$) in **base $3$ from the low end**, meeting at the interior seam $v_a + M_a \\eta = u_b + W_b \\xi$:",
            "   $$\\Delta_r = \\Delta_a + \\Delta_b + \\mu_a \\eta + \\mu_b \\xi, \\qquad C_r = M_b C_a + W_a C_b, \\qquad \\mu_r = W_b \\mu_a + M_a \\mu_b.$$",
            "   This single identity unites **endpoint equipoise** ($x_L = x_0 \\iff \\Delta_r = 0 \\iff C_r = \\mu_r u_r$), **route equipoise** (all $m - 1$ bracketings $r = a b$ telescope across their interior seams to the identical displacement $\\Delta_r$ with no parent cut: across all `11,098` cuts of the `789` first crossings with $3 \\le m \\le 16$, `0` prefixes descend on their own, `2,115` cuts have neither part descend while $\\Delta_r \\ge 1$, and `10,701 / 11,098` = `96.4%` are led by suffix carry $\\mu_b \\xi$), and **3-ruler reader equipoise** across the pairwise coprime semigroups $\\langle W, M\\rangle$, $\\langle M, \\mu\\rangle$, and $\\langle W, \\mu\\rangle$.",
            "4. **Odd-Step Logarithmic Product Upper Bound & Explicit Scope Boundary**:",
            "   Along any cycle-free excursion above odd $x_0 \\ge 3$ visiting $k \\ge 1$ odd steps $x_{j_0} = x_0 < x_{j_1}, \\dots, x_{j_{k-1}}$ (every subsequent odd iterate satisfies $3 \\nmid x_{j_r}$, forcing sorted odd values $y_{(r)} \\ge x_0 + 3r - 2$ for $r \\ge 1$), multiplicative carry inflation satisfies:",
            "   $$\\ln \\prod_{\\text{odd } j} \\left(1 + \\frac{1}{3 x_j}\\right) \\;\\le\\; \\frac{1}{3 x_0} + \\frac{1}{9}\\ln\\frac{x_0 + 3k - 5}{x_0 - 2} \\qquad (x_0 \\ge 3,\\; k \\ge 1).$$",
            "   **Scope Guard**: Both the All-Splits Return Equation and the odd-step logarithmic bound hold unconditionally, and exhaustive verification for $m \\le 28$ gives `canary = {cycle}` (isolating only the `{1, 2}` cycle at $m = 2$); asymptotic uniform closure across $m \\to \\infty$ remains open.",
            "",
            "### Small-$L$ Exact Verification Table (`L = 1, 2, 3, 4`)",
            "",
            "| Length $L$ | $2^L$ Words | Binary Scale $W = 2^L$ | Gain Sum $\\sum 3^{\\mathrm{wt}} = 4^L$ | Net Mass $\\sum \\mu$ (`+ / -` runs) | Pure Torque $\\sum C = L \\cdot 4^{L-1}$ | Exact Cycle Equipoise Runs ($\\Delta = u - v = 0 \\iff C = \\mu u$) |",
            "|---:|---:|---:|---:|---|---|---|",
            *small_l_rows,
        ]
    )

    sec_additions_body = "\n".join(
        [
            "Seven exact structural laws—together with the lifted 5-tuple nines-complement involution and Markov flux split—characterize scale symmetry, dual-face coupling, staircase bounds, and $H$-field convolutions across binary/ternary levers:",
            "",
            "1. **Scale-Symmetric Count Form & Rung Decrement Distribution**:",
            "   For every run $(W, M, C)$ of mass $\\mu = W - M$ (either sign) and every start $x_0$ realizing the run to $x_L$, step displacement $\\Delta = x_0 - x_L$ takes the identical floor-difference form on both the binary input scale $W$ and the ternary output scale $M$:",
            "   $$\\Delta = \\left\\lfloor \\frac{\\mu x_0}{W} \\right\\rfloor - \\left\\lfloor \\frac{C}{W} \\right\\rfloor = \\left\\lfloor \\frac{\\mu x_L}{M} \\right\\rfloor - \\left\\lfloor \\frac{C}{M} \\right\\rfloor, \\qquad \\Delta \\equiv -C \\cdot W^{-1} \\pmod{\\mu}, \\qquad u = \\left\\lfloor \\frac{W v}{M} \\right\\rfloor - \\left\\lfloor \\frac{C}{M} \\right\\rfloor.$$",
            "   Descents in a parity class are arithmetic-progression aliases spaced by $\\mu$. Because $C$ is odd and $W = 2^m$ is even on every non-empty odd-starting run, floor decrement $d_W = \\lfloor C/W \\rfloor < k/3$ and ceiling rung count $c_{\\mathrm{rung}} = \\lceil C/W \\rceil = d_W + 1$ bound any non-descending least start within $\\lceil C/W \\rceil$ treads of length $W/\\mu$ above zero. Collectively across all first crossings, $d_W = \\lfloor C/W \\rfloor$ distributes at $m = 16$ (`476` crossings) as **`{0: 20, 1: 438, 2: 18}`** and at $m = 27$ (`312,455` crossings) as **`{0: 281, 1: 154199, 2: 146915, 3: 11059, 4: 1}`**.",
            "2. **Shared Mass Across Positive and Negative Faces ($\\Delta + \\bar{\\Delta} = \\mu$)**:",
            "   Under 2-adic / width-wall complementation $\\bar{u} = W - 1 - u$, $\\bar{v} = M - 1 - v$, $\\bar{\\Delta} = \\bar{u} - \\bar{v}$, and $Z = C + \\mu = M\\bar{u} - W\\bar{v}$, the positive face $x$ and negative face ${\\sim}x = -1 - x$ share $\\mu$ while flipping offset sign:",
            "   $$\\Delta + \\bar{\\Delta} = \\mu, \\qquad W \\Delta = \\mu u - C \\;\\text{ (offset subtracts)}, \\qquad W \\bar{\\Delta} = \\mu \\bar{u} + Z \\;\\text{ (offset adds)}.$$",
            "   Consequently $\\bar{\\Delta} > 0$ holds **unconditionally** on every positive-mass run ($\\mu > 0$, since $\\mu \\bar{u} \\ge 0$ and $Z = C + \\mu > 0$), isolating all positive-side non-descent pressure inside $-C$.",
            "3. **Dual-Face Bend Ratios ($P$ on Odd Steps vs. $\\bar{P}$ on Even Steps)**:",
            "   Along a trajectory $x_0, \\dots, x_L$ and its complement ${\\sim}x_j = -1 - x_j$, $x$ is exact on even steps and bends upward on odd steps, whereas ${\\sim}x$ is exact on odd steps and bends downward on even steps:",
            "   $$P = \\prod_{\\text{odd } j}\\left(1 + \\frac{1}{3 x_j}\\right), \\quad \\bar{P} = \\prod_{\\text{even } j}\\left(1 - \\frac{1}{{\\sim}x_j}\\right), \\quad W x_L = M x_0 P, \\quad W({\\sim}x_L) = M({\\sim}x_0)\\bar{P}, \\quad C = M x_0(P - 1).$$",
            "   Barycenter ratio $c/x_0 = (P - 1)/(W/M - 1)$ exceeds $1$ iff $W x_0 \\le M x_0 P$, forcing $(2^m / 3^k)^9 \\le \\mathrm{e}^{3/x_0}(x_0 + 3k - 5)/(x_0 - 2)$ at any failing start $x_0 \\ge 3$.",
            "4. **Negative-Face Staircase Bound & Six Exact Records**:",
            "   Reading any negative cycle of length $L$ and $k$ odd steps from its member of least complement $w = {\\sim}x_{\\max} \\ge 0$ yields the parameter-free staircase bound:",
            "   $$w \\;\\le\\; \\frac{S(L + 1, k)}{3^k - 2^L} - 1, \\qquad S(m, k) = \\sum_{i=0}^{k-1} 2^{\\min(\\lfloor i\\log_2 3\\rfloor,\\; m - 1 - k + i)}\\,3^{k - 1 - i}.$$",
            "   This bound is **tight** at $-1$ (`(L, floor) = (1, 0)`) and at $\\{-5, -7, -10\\}$ (`(3, 4)`), with cumulative integer floor records across $1 \\le L < 580$ equal to **`(1, 0), (3, 4), (11, 26), (19, 218), (84, 6142), (569, 81062)`**.",
            "5. **Count-vs.-Size Criterion ($(a + 2)k^2 > 2 x_0$)**:",
            "   Let $a$ denote the next continued-fraction partial quotient of $\\log_2 3$ when $m/k$ is a convergent (and $a = 1$ otherwise). First-crossing non-descent requires $(a + 2)k^2 > 2 x_0$: this inequality fails at only **`27`** small starts $x_0 \\le 2{,}111$ (every one of which descends) and holds without exception from $2{,}112$ through $2^{40}$, where the maximum odd-step count observed at first crossing is **`347`** ($m \\le 550$) versus **`856,158`** permitted by $(a + 2)k^2 > 2 x_0$. Its all-times companion $(a + 2)k^2 > 2 y$ ($y$ least prior iterate) records `593` returns across $3 \\le x_0 \\le 4{,}614$ (`0` at first crossings) and `0` across $4{,}615 \\le x_0 < 2^{30}$.",
            "6. **Whole/Sub Tree Return ($r = 1 s$)**:",
            "   Prepending an initial odd step to $s$ (`r = 1 s`, $W_r = 2 W_s$, $M_r = 3 M_s$) steps canonical start $u_r$ to $T(u_r) = u_s + W_s \\xi$ with ternary carry $\\xi \\in \\{0, 1, 2\\}$, locking child and parent displacements via:",
            "   $$3 \\Delta_r \\;=\\; 3 \\Delta_s - (u_s + 1) + \\xi \\mu_r \\qquad (\\xi \\in \\{0, 1, 2\\}).$$",
            "   Verified across all `789` first crossings for $3 \\le m \\le 16$ (and equipartitioned across all `81,118` crossings for $m \\le 24$ as `{0: 27,047, 1: 27,018, 2: 27,053}`).",
            "7. **Calibrated $H$-Field Convolutions & Verification Frontier**:",
            "   Writing $\\delta_k = \\mathrm{arrival}_k \\bmod 2$ ($\\delta_0 = 0$) for prefix-iterate arrival parity before step $k$, canonical start bits satisfy pointwise balance $\\mathrm{bits}(u)_k \\oplus r_k \\oplus \\delta_k = 0$, closing every linear `[8,4,4]` parity check $H(\\mathrm{bits}(u)) \\oplus H(r) \\oplus H(\\delta) = 0$. At $m = 8$ ($k = 5$), puncturing the horizon seat ($r_7 = 0$) leaves the `5/2` partition whose **`7`** first crossings hit nonzero 3-bit horizon-relative addresses **`1..7` once each**. At $m = 16$ ($k = 10$), the **`476`** first crossings factor at the midpoint into exact Cartesian products $6 \\mid 4$ (`12 x 23 = 276`), $7 \\mid 3$ (`6 x 30 = 180`), and $8 \\mid 2$ (`1 x 20 = 20`, `276 + 180 + 20 = 476`), so combined `[8,4,4]` address counts equal the exact XOR-convolution of half-run label histograms; at $m = 21$ (`8,045` crossings), arrival parity has collective algebraic degree `> 3` in record places and start digits (`> 2` in odd-step slack bits). Computationally, $\\sigma = \\tau$ holds for every $\\tau \\le 17{,}087{,}914$ ($\\lvert x\\rvert \\le 2^{40}$), and all cycles in $\\mathbb{Z}$ of length $\\le 6{,}820{,}118$ are the **`5` known cycles** ($\\{0\\}$, $\\{-1\\}$, $\\{1, 2\\}$, $\\{-5, -7, -10\\}$, and the 11-cycle of $-17$).",
            "8. **Lifted 5-Tuple Nines-Complement Involution (`999,999` Carry Inverse) & Markov Flux Split**:",
            "   On the period-6 decimal quotient deck ($B = 10^6 - 1 = 999{,}999$, digit sum $\\sum_{j=0}^5 A_j = 27$) coupled by cyclic carry coboundary $U_j = A_j + 10 c_j - c_{(j+1)\\bmod 6}$, naive scalar reflection $U_j \\mapsto 27 - U_j$ fails on digits alone because carry transport couples adjacent seats. Lifting to the 5-tuple $(S, U, A, c, z)$ yields an exact involution ($J^2 = \\mathrm{id}$) paired with an integer-exact carry coboundary inverse:",
            "   $$J(S, U, A, c, z) = (\\Omega \\setminus S,\\; 27 - U,\\; 9 - A,\\; 2 - c,\\; 1 - z), \\qquad c_j = \\frac{1}{999999}\\sum_{k=0}^5 10^{5-k}\\bigl(U_{(j+k)\\bmod 6} - A_{(j+k)\\bmod 6}\\bigr).$$",
            "   On any stationary or driven transition flux matrix $J_{\\mathrm{flux}}$, the companion **Markov Flux Split** $J_{\\mathrm{flux}} = \\frac{1}{2}(J_{\\mathrm{flux}} + J_{\\mathrm{flux}}^T) + \\frac{1}{2}(J_{\\mathrm{flux}} - J_{\\mathrm{flux}}^T)$ orthogonally separates reversible two-way edge traffic from divergence-free steady-state cycle circulation.",
            "   - **Evaluation Precedence (`evaluation order`) & Minimal Interface (`minimal interface`)**: Multiply $x_0$ by $\\mu$ **first** before taking $\\lfloor \\mu x_0 / W \\rfloor - \\lfloor C / W \\rfloor$ (taking $\\lfloor x_0 / W \\rfloor$ first drops sub-scale lever drift $\\lfloor \\mu u / W \\rfloor - \\lfloor C / W \\rfloor$); and reconstruct cyclic carries $c_j$ via the `999,999` coboundary inverse **first** before applying nines-complement reflection $J$ (omitting $c \\mapsto 2 - c$ breaks $U_j = A_j + 10 c_j - c_{j+1}$ by $9(2 - c_j)$). Across $r = 1 s$, the single ternary carry $\\xi \\in \\{0, 1, 2\\}$ is the minimal lossless tree-return pin.",
        ]
    )

    return [
        ("Zero-Net-Mass Affine Run Couple, All-Splits Return Equation & Odd-Step Logarithmic Bound", body),
        ("Scale-Symmetric Count Form, Dual-Face Bends, Calibrated H-Field Convolutions & Lifted Nines-Complement", sec_additions_body),
    ]


def _make_free_vs_coupled_operator_bespoke(op_kind: str):
    """Return a `bespoke_sections_fn` contrasting `|N(R)| = 0` free Cartesian product scenes
    against `|N(R)| > 0` coupled scenes for `OP-AMPERSAND`, `OP-COMMA`, and `OP-COLON`."""
    def _fn(
        ax_mod: Any,
        scene_cache: dict[str, dict[str, Any]],
        greek_op_cache: dict[str, dict[str, Any]],
        num_duel3_mod: Any,
    ) -> list[tuple[str, str]]:
        del ax_mod, num_duel3_mod
        sc_free = scene_cache["interaction_constitution:admission_joint_parameters"]
        sc_join = scene_cache["interaction_constitution:join_projection_order"]
        sc_alpha = scene_cache["interaction_constitution:alphabet_encoding_return"]
        sc_cal = scene_cache["magnetic:section_independent_calibration"]
        sc_em = scene_cache["magnetic:electromagnetic_gauge_transport"]
        gm_iota = greek_op_cache["Iota_incidence"]

        assert sc_free["shared_not_maybes_count"] == 0

        if op_kind == "ampersand":
            heading = "Null Forbidden-Pair Locus (|N(R)| = 0 Free Product) vs. Coupled Intersection"
            intro = (
                "On `interaction_constitution:admission_joint_parameters` ($\\lvert K\\rvert = 4$), intersection `&` (`H_a \\cap H_b`) acts on an **Archetype II free Cartesian product** where $\\lvert N(R)\\rvert = 0$: every marginal pair $(a, b) \\in \\{0, 1\\}^2$ is realized, all four contingency cells have unit weight `(1, 1, 1, 1)`, and `xor_gap = 0`. "
                "On coupled relational and bitwise carriers ($\\lvert N(R)\\rvert > 0$), marginal attainability no longer implies joint intersection attainability:"
            )
            compare_rows = [
                (
                    "`admission_joint_parameters`",
                    f"`{sc_free['carrier_size']}`",
                    f"`{sc_free['distinct_primary_count']}x{sc_free['distinct_further_count']}={sc_free['used_product_size']}`",
                    f"`{sc_free['attained_joint_count']}`",
                    f"**`{sc_free['shared_not_maybes_count']}`**",
                    "Free $2 \\times 2 = 4$ switch square: every $H_a \\cap H_b$ is a non-empty singleton (`(1,1,1,1)`, `xor_gap=0`)",
                ),
                (
                    "`join_projection_order`",
                    f"`{sc_join['carrier_size']}`",
                    f"`{sc_join['distinct_primary_count']}x{sc_join['distinct_further_count']}={sc_join['used_product_size']}`",
                    f"`{sc_join['attained_joint_count']}`",
                    f"`{sc_join['shared_not_maybes_count']}`",
                    "Coupled pipeline: 4 marginal pairs (`(0,2), (1,0), ...`) have empty intersection $H_a \\cap H_b = \\varnothing$",
                ),
                (
                    "`alphabet_encoding_return`",
                    f"`{sc_alpha['carrier_size']}`",
                    f"`{sc_alpha['distinct_primary_count']}x{sc_alpha['distinct_further_count']}={sc_alpha['used_product_size']}`",
                    f"`{sc_alpha['attained_joint_count']}`",
                    f"`{sc_alpha['shared_not_maybes_count']}`",
                    "Script/codepoint binding: each codepoint belongs to one case family, forbidding all cross-family pairs",
                ),
                (
                    "Greek op `Iota_incidence`",
                    f"`{gm_iota['carrier_size']}`",
                    f"`{gm_iota['distinct_primary_count']}x{gm_iota['distinct_further_count']}={gm_iota['used_product_size']}`",
                    f"`{gm_iota['attained_joint_count']}`",
                    f"`{gm_iota['shared_not_maybes_count']}`",
                    "4-bit mask law $\\mathrm{wt}(x \\mathbin{\\&} y) \\le \\mathrm{wt}(x \\mathbin{\\vert} y)$ forbids all pairs with overlap exceeding union",
                ),
            ]
        elif op_kind == "comma":
            heading = "Free Cartesian Pairing (|N(R)| = 0) vs. Constrained Relational Tuple Join"
            intro = (
                "Writing an ordered pair `(a, b)` with `,` has two sharply distinct behaviors depending on whether $N(R) = (I_1 \\times I_2) \\setminus A(R)$ is empty. "
                "On `admission_joint_parameters` ($\\lvert K\\rvert = 4$), `(a, b)` spans the full $2 \\times 2 = 4$ Cartesian grid ($\\lvert N(R)\\rvert = 0$); on coupled domains, `(q_1(x), q_2(x))` is restricted to the shared-occurrence graph $A(R) \\subsetneq I_1 \\times I_2$:"
            )
            compare_rows = [
                (
                    "`admission_joint_parameters`",
                    f"`{sc_free['carrier_size']}`",
                    f"`{sc_free['distinct_primary_count']}x{sc_free['distinct_further_count']}={sc_free['used_product_size']}`",
                    f"`{sc_free['attained_joint_count']}`",
                    f"**`{sc_free['shared_not_maybes_count']}`**",
                    "Free product $A(R) = I_1 \\times I_2$: ordered slots `(0,1) != (1,0)` vary independently without coupling",
                ),
                (
                    "`join_projection_order`",
                    f"`{sc_join['carrier_size']}`",
                    f"`{sc_join['distinct_primary_count']}x{sc_join['distinct_further_count']}={sc_join['used_product_size']}`",
                    f"`{sc_join['attained_joint_count']}`",
                    f"`{sc_join['shared_not_maybes_count']}`",
                    "Projecting channels separately then pairing fabricates 4 phantom tuples absent from the 5-row table",
                ),
                (
                    "`section_independent_calibration`",
                    f"`{sc_cal['carrier_size']}`",
                    f"`{sc_cal['distinct_primary_count']}x{sc_cal['distinct_further_count']}={sc_cal['used_product_size']}`",
                    f"`{sc_cal['attained_joint_count']}`",
                    f"`{sc_cal['shared_not_maybes_count']}`",
                    "Telescoping law $(s_2 - s_1) + (s_1 - s_0) = s_2 - s_0$ rules out inconsistent leg-sum combinations",
                ),
            ]
        else:
            heading = "Independent Channel Typing (|N(R)| = 0) vs. Coupled Namespace & Gauge Binding"
            intro = (
                "The colon binder `:` (`domain:scene_name` and `x : T`) anchors symbols to their declared carrier before evaluation. "
                "Comparing its primary Archetype II bench (`admission_joint_parameters`, $\\lvert N(R)\\rvert = 0$) against its coupled gauge and encoding domains illustrates why explicit namespace binding is mandatory:"
            )
            compare_rows = [
                (
                    "`admission_joint_parameters`",
                    f"`{sc_free['carrier_size']}`",
                    f"`{sc_free['distinct_primary_count']}x{sc_free['distinct_further_count']}={sc_free['used_product_size']}`",
                    f"`{sc_free['attained_joint_count']}`",
                    f"**`{sc_free['shared_not_maybes_count']}`**",
                    "Orthogonal $2 \\times 2 = 4$ parameter typing: primary and secondary slots vary independently (`xor_gap=0`)",
                ),
                (
                    "`electromagnetic_gauge_transport`",
                    f"`{sc_em['carrier_size']}`",
                    f"`{sc_em['distinct_primary_count']}x{sc_em['distinct_further_count']}={sc_em['used_product_size']}`",
                    f"`{sc_em['attained_joint_count']}`",
                    f"`{sc_em['shared_not_maybes_count']}`",
                    "Loop holonomy constrains edge/node gauge shifts across `magnetic:electromagnetic_gauge_transport`",
                ),
                (
                    "`alphabet_encoding_return`",
                    f"`{sc_alpha['carrier_size']}`",
                    f"`{sc_alpha['distinct_primary_count']}x{sc_alpha['distinct_further_count']}={sc_alpha['used_product_size']}`",
                    f"`{sc_alpha['attained_joint_count']}`",
                    f"`{sc_alpha['shared_not_maybes_count']}`",
                    "Explicit `(script : form : family)` typing prevents homographs (`O`, `0`, `Omicron`) from colliding",
                ),
            ]

        md_rows = [
            f"| {dom} | {k_s} | {u_s} | {a_s} | {n_s} | {note} |"
            for dom, k_s, u_s, a_s, n_s, note in compare_rows
        ]
        body = "\n".join(
            [
                intro,
                "",
                "| Carrier / Operation | $\\lvert K\\rvert$ | Marginal Grid $\\lvert U(R)\\rvert$ | Attained $\\lvert A(R)\\rvert$ | Forbidden $\\lvert N(R)\\rvert$ | Null-Place vs. Coupled Behavior |",
                "|---|---:|---|---:|---:|---|",
                *md_rows,
            ]
        )
        return [(heading, body)]

    return _fn


def _bespoke_op_star_zero_absorber(
    ax_mod: Any,
    scene_cache: dict[str, dict[str, Any]],
    greek_op_cache: dict[str, dict[str, Any]],
    num_duel3_mod: Any,
) -> list[tuple[str, str]]:
    """Live-compute the 3-stratum zero-absorber gauge decomposition of `port_dual_transport` for `OP-STAR`."""
    del scene_cache, greek_op_cache, num_duel3_mod
    rows = ax_mod.law_output_rows(ax_mod.law_scene_rows("interaction_constitution:port_dual_transport"))
    assert len(rows) == 75
    nonzero_power = [r for r in rows if r[1] != 0]
    single_axis_zero = [r for r in rows if r[1] == 0 and (r[0][0] != 0 or r[0][1] != 0)]
    origin_double_zero = [r for r in rows if r[0][0] == 0 and r[0][1] == 0]
    assert (len(nonzero_power), len(single_axis_zero), len(origin_double_zero)) == (48, 24, 3)

    def distribution(group):
        records = {(p,a,b) for _,p,(a,b) in group}
        sizes = [len(ax_mod.port_explanations(*record)) for record in records]
        assert sum(sizes) == len(group)
        return " | ".join(str(sizes.count(n)) for n in (1,2,3))

    body = "\n".join(
        [
            "Can the scale be read from power and both scaled coordinates? Write $(P,a,b)=(ef,e/s,sf)$ for integer effort and flow between −2 and 2 and scale 1, 2 or 3. At $(2,1,2)$ the inputs $(1,2,1)$ and $(2,1,2)$ both fit. At $(0,0,2)$ the alternatives are $(0,2,1)$ and $(0,1,2)$.",
            "",
            "For each allowed scale $k$, the only candidate is $(ka,b/k,k)$. Keep it exactly when $P=ab$ and both factors are admitted integers. Substitution proves sufficiency. At $(1/2,1/2,1)$ the product agrees but no common scale exists. Integral effort requires 2 while integral flow requires 1.",
            "",
            "| Factors | Inputs | Records with one input | Two | Three |",
            "|---|---:|---:|---:|---:|",
            f"| Both nonzero | 48 | {distribution(nonzero_power)} |",
            f"| Exactly one zero | 24 | {distribution(single_axis_zero)} |",
            f"| Both zero | 3 | {distribution(origin_double_zero)} |",
            "",
            "At scales 1 and 2 the factors must be $(u,2v)$ and $(2u,v)$ with $u,v$ in $\\{-1,0,1\\}$. Four choices have both nonzero, four have one zero. A common record with scale 3 requires a multiple of three in each bounded factor family, hence both zero. Thus 75 inputs occupy 65 records.",
            "",
            "Given a nonzero effort, $s=e/a$. Given a nonzero flow, $s=b/f$. Either extra measurement fails along its own zero axis. Scale parity separates every doublet, so one extra bit is necessary and sufficient for the original factors. At zero effort and flow the factors already agree but the complete input requires three scale labels.",
            "",
            "If several reports share one scale, intersect their allowed scales. Reports $(1,1,1)$ and $(1,1/3,3)$ each fix a different odd scale. Identifying odd scales here would invent a common setting. Conversely $(2,1,2)$ and $(2,1/2,4)$ together admit only scale 2. See [normalization at power zero](https://github.com/TheCosmicPattern/dossiers/blob/main/OPERATORS/OP_13_DOUBLE_SLASH_SCENE_NORM_DOSSIER.md), [the inverse](../methodologies/internal_relations_and_registry.py) and [the cost of sharing only parity](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/RESEARCH.md#which-reports-can-share-a-scale).",
        ]
    )
    return [("Which scales fit the same report?", body)]


def _bespoke_op_slash_singular_divisor(
    ax_mod: Any,
    scene_cache: dict[str, dict[str, Any]],
    greek_op_cache: dict[str, dict[str, Any]],
    num_duel3_mod: Any,
) -> list[tuple[str, str]]:
    """Live-compute the `m = 0` zero-mass action relation on `action_coefficient_return` for `OP-SLASH`."""
    del scene_cache, greek_op_cache, num_duel3_mod
    rows = ax_mod.law_output_rows(ax_mod.law_scene_rows("interaction_constitution:action_coefficient_return"))
    assert len(rows) == 54
    reg_rows = [r for r in rows if r[0][0] != 0]
    all_real_rows = [r for r in rows if r[1] == ("all-real",)]
    empty_rows = [r for r in rows if r[1] == ("empty",)]
    assert (len(reg_rows), len(all_real_rows), len(empty_rows)) == (36, 4, 14)

    body = "\n".join(
        [
            "In `interaction_constitution:action_coefficient_return` ($\\lvert K\\rvert = 54$ tuples $(m, k, q, u)$ for $m x + k q = u$), the same equation admits the following solution sets at the stated configurations (`36 + 4 + 14 = 54`):",
            "",
            "| Divisor Regime in $m x + k q = u$ | State Count | Divisor & Residual Condition | Solver Output (`Obs 1`) | Joint Horizon $\\lvert H(\\Omega)\\rvert$ | Geometric & Topological Meaning |",
            "|---|---:|---|---|---|---|",
            f"| **1. Regular Invertible Divisor** | `{len(reg_rows)}` | $m \\in \\{{1, 2\\}}$ ($m \\ne 0$) | Exact rational `(u - k*q) / m` | **`1`** (singleton) | Unique point intersection; `(m, k, q)` + ratio determines $u = m x + k q$ uniquely |",
            f"| **2. Zero mass, consistent** | `{len(all_real_rows)}` | $m = 0$ and $u = k q$ (`0 * x = 0`) | `('all-real',)` | **`1`** (`u` pinned to `k*q`) | Coefficient rank is zero; every real x satisfies the equation |",
            f"| **3. Zero mass, inconsistent** | **`{len(empty_rows)}`** | $m = 0$ and $u \\ne k q$ (`0 * x = c != 0`) | `('empty',)` ($\\lvert H(p)\\rvert = 14$) | **`[2, 3]`** (unpinned $u \\ne k q$) | Empty solution set $\\varnothing$; `(0, k, q)` leaves $2$ or $3$ inconsistent $u$-values indistinguishable |",
        ]
    )
    body += "\n\n" + "**How does the whole relation realign near zero mass?** Write $r=u-kq$, so the same incidence is $r=mx$. For any admitted sequence of real configurations with $m\\ne0$ approaching zero, $x$ stays bounded iff $r=O(|m|)$, and $x\\to\\ell$ iff $r-m\\ell=o(|m|)$. These follow by division only at the nonzero masses. If the scene admits $u=kq+m\\ell$, every finite $\\ell$ at $m=0,\\ r=0$ is attained by such a realignment. At $m=0,\\ r\\ne0$ no bounded realizing sequence can converge to that configuration. If $u,k,q,m$ are restricted, retain their actual joint possibilities; the 54-point table by itself provides no limiting process. Neither undefined division nor a prescribed bifurcation accounts for this relation."
    return [("The action relation at zero mass (`m = 0`)", body)]


def _bespoke_op_norm_scene_boundary_guard(
    ax_mod: Any,
    scene_cache: dict[str, dict[str, Any]],
    greek_op_cache: dict[str, dict[str, Any]],
    num_duel3_mod: Any,
) -> list[tuple[str, str]]:
    """Live-verify `U/M + E/M = 1` across `scene_cache` and document the `M(x) = 0` singleton/pure-gauge guard."""
    del greek_op_cache, num_duel3_mod
    for sref in ax_mod.ALPHABET_SCENE_REFS:
        sm = scene_cache[sref]
        assert sm["sample_U_primary"] + sm["sample_not_H_primary"] == sm["sample_M"]
        assert sm["sample_M"] == sm["carrier_size"] - sm["sample_H_joint"]

    singleton_rows = (("only_state", (1, 1)),)
    u_zero, m_zero = ax_mod.scene_completion_balance(singleton_rows, "only_state", (0, 1), (0,))
    assert (u_zero, m_zero) == (0, 0)

    sc_adm = scene_cache["interaction_constitution:admission_joint_parameters"]
    sc_lin = scene_cache["interaction_constitution:linear_elimination"]
    port = ax_mod.law_scene_rows("interaction_constitution:port_dual_transport")
    def port_row(source):
        u, m = ax_mod.scene_completion_balance(port, source, (0,1,2), (0,))
        return (f"| `port_dual_transport` at `{source}` | {len(port)} | {len(port)-m} | {m} "
                f"| ({u}, {m-u}) | ({u}/{m}, {m-u}/{m}) |")
    sc_hol = scene_cache["interaction_constitution:holonomy_not_emission"]

    body = "\n".join(
        [
            "Which other occurrences can the full record distinguish from the reference? Their number is $M(x) = \\lvert K\\rvert - \\lvert H(\\Omega; x)\\rvert$. Of these, $U$ remain unresolved at the retained observations and $E$ are excluded. When $M>0$, `//s` expresses each count as a fraction of this same population.",
            "",
            "| Domain / Boundary Specimen | $\\lvert K\\rvert$ | $\\lvert H(\\Omega; x)\\rvert$ | Span $M(x) = \\lvert K\\rvert - \\lvert H(\\Omega)\\rvert$ | Anchor $(U,\\, E)$ | Normalized Completion Pair |",
            "|---|---:|---:|---:|---|---|",
            f"| `admission_joint_parameters` | `{sc_adm['carrier_size']}` | `{sc_adm['sample_H_joint']}` | `{sc_adm['sample_M']}` | `({sc_adm['sample_U_primary']}, {sc_adm['sample_not_H_primary']})` | `({sc_adm['sample_U_primary']}/{sc_adm['sample_M']}, {sc_adm['sample_not_H_primary']}/{sc_adm['sample_M']})` (`1/3 + 2/3 = 1`) |",
            f"| `holonomy_not_emission` (`E = 0`) | `{sc_hol['carrier_size']}` | `{sc_hol['sample_H_joint']}` | `{sc_hol['sample_M']}` | `({sc_hol['sample_U_primary']}, {sc_hol['sample_not_H_primary']})` | `(1, 0)` (`3/3 + 0/3 = 1` at null boundary exclusion) |",
            f"| `linear_elimination` | `{sc_lin['carrier_size']}` | `{sc_lin['sample_H_joint']}` | `{sc_lin['sample_M']}` | `({sc_lin['sample_U_primary']}, {sc_lin['sample_not_H_primary']})` | `({sc_lin['sample_U_primary']}/{sc_lin['sample_M']}, {sc_lin['sample_not_H_primary']}/{sc_lin['sample_M']})` (`1/6 + 5/6 = 1`) |",
            port_row((-2,0,1)),
            port_row((0,2,1)),
            port_row((0,0,1)),
            f"| **Singleton / Pure-Gauge Limit** | `1` | `1` | **`{m_zero}`** | `({u_zero}, 0)` | **`(U, M) = (0, 0)` guard** — no `0/0` ratio is manufactured when $\\lvert H(\\Omega)\\rvert = \\lvert K\\rvert$ |",
        ]
    )
    body += ("\n\nAll three port references have zero power. Of the 27 matching inputs, "
             "[the full record](https://github.com/TheCosmicPattern/dossiers/blob/main/OPERATORS/OP_04_STAR_MULT_CONVOLVE_DOSSIER.md#4-which-scales-fit-the-same-report) still identifies a class of size "
             "$k=1,2,3$. Remove that same class from both counts. The unresolved fraction is "
             "$(27-k)/(75-k)$ and the other 48 inputs remain excluded throughout.")
    return [("Which occurrences are removed from both counts?", body)]


def _bespoke_op_paren_all_splits_seam_carry(
    ax_mod: Any,
    scene_cache: dict[str, dict[str, Any]],
    greek_op_cache: dict[str, dict[str, Any]],
    num_duel3_mod: Any,
) -> list[tuple[str, str]]:
    """Live-verify the Associahedral Non-Parentage & All-Splits Seam-Carry Law across all 11,098 cuts
    of the 789 lever first crossings (3 <= m <= 16) for `OP-PAREN`."""
    del ax_mod, scene_cache, greek_op_cache, num_duel3_mod

    run_memo: dict[tuple[int, ...], tuple[int, int, int, int, int]] = {}

    def _rc(vec: tuple[int, ...]) -> tuple[int, int, int, int, int]:
        res = run_memo.get(vec)
        if res is None:
            res = _compute_affine_run_class(vec)
            run_memo[vec] = res
        return res

    first_crossings: list[tuple[int, ...]] = []
    stack: list[tuple[tuple[int, ...], int, int]] = [((1,), 2, 3)]
    while stack:
        prefix, w_cur, m_cur = stack.pop()
        plen = len(prefix)
        if plen < 16:
            for bit in (1, 0):
                nxt = prefix + (bit,)
                nlen = plen + 1
                nw = w_cur << 1
                nm = m_cur * 3 if bit == 1 else m_cur
                if nw > nm:
                    if nlen >= 3:
                        first_crossings.append(nxt)
                else:
                    stack.append((nxt, nw, nm))

    assert len(first_crossings) == 789
    total_cuts = 0
    prefix_desc_cnt = 0
    neither_desc_cnt = 0
    suffix_carry_largest_cnt = 0

    for r in first_crossings:
        w_r, m_r, u_r, v_r, c_r = _rc(r)
        d_r = u_r - v_r
        assert d_r >= 1
        rlen = len(r)
        for cut in range(1, rlen):
            total_cuts += 1
            a, b = r[:cut], r[cut:]
            w_a, m_a, u_a, v_a, c_a = _rc(a)
            w_b, m_b, u_b, v_b, c_b = _rc(b)
            mu_a = w_a - m_a
            mu_b = w_b - m_b
            d_a = u_a - v_a
            d_b = u_b - v_b
            eta = u_r // w_a
            xi = v_r // m_b
            assert u_r == u_a + w_a * eta and v_r == v_b + m_b * xi
            assert v_a + m_a * eta == u_b + w_b * xi
            assert d_r == d_a + d_b + mu_a * eta + mu_b * xi
            assert c_r == m_b * c_a + w_a * c_b
            if d_a > 0:
                prefix_desc_cnt += 1
            if d_a <= 0 and d_b <= 0:
                neither_desc_cnt += 1
            four_terms = (d_a, d_b, mu_a * eta, mu_b * xi)
            if mu_b * xi > 0 and mu_b * xi >= max(four_terms):
                suffix_carry_largest_cnt += 1

    assert (total_cuts, prefix_desc_cnt, neither_desc_cnt, suffix_carry_largest_cnt) == (11098, 0, 2115, 10701)

    # Worked 6-cut witness table for r = (1, 1, 1, 0, 1, 0, 0) of length m = 7
    r7 = (1, 1, 1, 0, 1, 0, 0)
    w_r7, m_r7, u_r7, v_r7, _ = _rc(r7)
    assert (w_r7, m_r7, u_r7, v_r7) == (128, 81, 7, 5)
    cut_rows: list[str] = []
    for p in range(1, 7):
        a, b = r7[:p], r7[p:]
        w_a, m_a, u_a, v_a, _ = _rc(a)
        w_b, m_b, u_b, v_b, _ = _rc(b)
        mu_a, mu_b = w_a - m_a, w_b - m_b
        d_a, d_b = u_a - v_a, u_b - v_b
        eta = u_r7 // w_a
        xi = v_r7 // m_b
        seam = v_a + m_a * eta
        a_bits = "".join(str(x) for x in a)
        b_bits = "".join(str(x) for x in b)
        cut_rows.append(
            f"| `{p}` | `({a_bits})({b_bits})` | `({u_a}, {v_a}), ({u_b}, {v_b})` | "
            f"`({eta}, {xi})` | `{seam}` | `{d_a} + ({d_b}) + ({mu_a * eta}) + ({mu_b * xi}) = 2` |"
        )

    pct_s = f"{100.0 * suffix_carry_largest_cnt / total_cuts:.1f}%"
    body = "\n".join(
        [
            "Why **no single bracketing $r = a b$ is the mathematical parent of the others**: for any binary/ternary parity run $r \\in \\{0, 1\\}^m$ of length $m \\ge 2$ with canonical congruence pair $x_0 = u_r + W_r q \\mapsto x_m = v_r + M_r q$ ($0 \\le u_r < W_r = 2^m$, $0 \\le v_r < M_r = 3^{\\mathrm{wt}(r)}$, $\\Delta_r = u_r - v_r$), placing an inverted seam `)(` at **any** of the $m - 1$ interior cuts $r = a b$ ($1 \\le \\lvert a\\rvert < m$) reads $u_r = u_a + W_a \\eta$ in base $2$ from the low end and $v_r = v_b + M_b \\xi$ in base $3$ from the low end, yielding the **All-Splits Seam-Carry Law**:",
            "",
            "$$\\Delta_r = \\Delta_a + \\Delta_b + \\mu_a \\eta + \\mu_b \\xi, \\qquad \\eta = \\left\\lfloor \\frac{u_r}{W_a} \\right\\rfloor, \\quad \\xi = \\left\\lfloor \\frac{v_r}{M_b} \\right\\rfloor, \\qquad v_a + M_a \\eta = u_b + W_b \\xi,$$",
            "",
            "where $v_a + M_a \\eta = u_b + W_b \\xi$ is the exact shared interior waypoint at the `(a)(b)` boundary seam, $\\mu_a = W_a - M_a$, and $\\mu_b = W_b - M_b$.",
            "",
            f"- **Exhaustive Pillar 8 Cut Census (`3 <= m <= 16`: `{len(first_crossings)}` First Crossings, `{total_cuts:,}` Cuts)**:",
            f"  1. **Zero Prefix Self-Descents (`{prefix_desc_cnt} / {total_cuts:,}`)**: Because $2^t < 3^{{\\mathrm{{wt}}(a)}}$ (`mu_a < 0`) holds on every proper prefix $a$ of a first crossing, the prefix's own least start **never descends** ($\\Delta_a \\le 0$ in all `{total_cuts:,}` cuts).",
            f"  2. **Emergent Whole Descent Without Sub-Part Descent (`{neither_desc_cnt:,} / {total_cuts:,}` Cuts)**: In **`{neither_desc_cnt:,}` cuts**, **neither part's own least start descends** ($\\Delta_a \\le 0$ and $\\Delta_b \\le 0$) while the whole run strictly descends ($\\Delta_r \\ge 1$ across all `{len(first_crossings)}` first crossings)—proving descent is carried across the `)(` seam rather than inherited from a standalone sub-run.",
            f"  3. **Dominance of Suffix Seam Carry $\\mu_b \\xi$ (`{suffix_carry_largest_cnt:,} / {total_cuts:,}` Cuts = `{pct_s}`)**: In **`{suffix_carry_largest_cnt:,} / {total_cuts:,}` cuts (`{pct_s}`)**, the single largest positive contributor to $\\Delta_r$ is the **suffix carry $\\mu_b \\xi$ across the cut**.",
            "- **`WHETHER` Scope Guard**: The exact All-Splits Seam-Carry identity $\\Delta_r = \\Delta_a + \\Delta_b + \\mu_a \\eta + \\mu_b \\xi$ is proved at all finite lengths $m \\ge 2$ (with `canary = {cycle}` verified on all first crossings through $m \\le 28$); establishing a uniform positive lower bound on $\\Delta_r$ across $m \\to \\infty$ remains open.",
            "",
            "### Worked All-Splits Verification Across All `6` Cuts of `r = (1,1,1,0,1,0,0)` (`u_r = 7 -> v_r = 5, Delta_r = 2`)",
            "",
            "| Cut $p$ | Bracketing `(a)(b)` | Sub-Pairs `(u_a, v_a), (u_b, v_b)` | Carries $(\\eta, \\xi)$ | Seam $v_a + M_a \\eta = u_b + W_b \\xi$ | All-Splits Sum $\\Delta_a + \\Delta_b + \\mu_a \\eta + \\mu_b \\xi = \\Delta_r$ |",
            "|---:|---|---|---|---:|---|",
            *cut_rows,
        ]
    )
    return [("Associahedral Bracketing & All-Splits Seam-Carry Law (`11,098` Cuts Across `789` First Crossings)", body)]


_OPERATOR_TRANSPORT_CACHE: dict[str, Any] | None = None


def _get_operator_transport_facts() -> dict[str, Any]:
    """Live-verify and cache the four cross-operator unification & transport theorems:
    1. 16-op prefix-carry selector `CROSS(Lp, Lg, Lc, Ln; a, b) = (P & Lp) ^ (G & Lg) ^ ((C << 1) & Lc) ^ Ln`,
    2. Support-restricted pair orientation coding `u + v = 2(u & v) + (u ^ v)` needing `wt(k)` bits `s = u & k`,
    3. `1,023`-pair 5-operator `divmod(b*x, p)` record transport (`880 / 1,023` uncentered affine product failures),
    4. `7,680`-pair cyclotomic bitmask overlap `P(u)*P(v) = P(u ^ v) * P(u & v)^2` across bases `b = 2..31`.
    """
    global _OPERATOR_TRANSPORT_CACHE
    if _OPERATOR_TRANSPORT_CACHE is not None:
        return _OPERATOR_TRANSPORT_CACHE
    from math import gcd

    # 1. 16-Operation Prefix-Carry Unification & Support-Restricted Pair Orientation on 4-bit words:
    # Evaluation Order: Propagate parallel prefix carry C from P = a ^ b and G = a & b FIRST before
    # applying selector mask Lc in `(P & Lp) ^ (G & Lg) ^ ((C << 1) & Lc) ^ Ln`; masking C before ripple
    # propagation severs carry chains.
    # Minimal Interface: Given shared meet h = u & v and symmetric difference k = u ^ v (h & k = 0),
    # ordered-pair recovery needs ONLY wt(k) orientation bits s = u & k supported on k.
    mask4 = 0xF

    def _prefix_carry4(a4: int, b4: int) -> int:
        p = (a4 ^ b4) & mask4
        g = (a4 & b4) & mask4
        c = 0
        cin = 0
        for bit_i in range(4):
            cout = ((g >> bit_i) & 1) | (((p >> bit_i) & 1) & cin)
            c |= cout << bit_i
            cin = cout
        return c

    def _cross4(lp: int, lg: int, lc: int, ln: int, a4: int, b4: int) -> int:
        p = (a4 ^ b4) & mask4
        g = (a4 & b4) & mask4
        c = _prefix_carry4(a4, b4)
        return ((p & lp) ^ (g & lg) ^ (((c << 1) & mask4) & lc) ^ ln) & mask4

    orient_bits_total = 0
    for u4 in range(16):
        for v4 in range(16):
            # Verify 16-op prefix-carry instances:
            assert _cross4(mask4, 0, 0, 0, u4, v4) == (u4 ^ v4)
            assert _cross4(0, mask4, 0, 0, u4, v4) == (u4 & v4)
            assert _cross4(mask4, mask4, 0, 0, u4, v4) == (u4 | v4)
            assert _cross4(0, mask4, 0, mask4, u4, v4) == ((~(u4 & v4)) & mask4)
            assert _cross4(mask4, 0, mask4, 0, u4, v4) == ((u4 + v4) & mask4)
            # Complement-conjugated subtraction: ~ADD(~u, v) == (u - v) mod 16
            inv_u = (~u4) & mask4
            sub_uv = (~_cross4(mask4, 0, mask4, 0, inv_u, v4)) & mask4
            assert sub_uv == ((u4 - v4) & mask4)
            # Support-restricted pair orientation coding:
            h_meet = u4 & v4
            k_xor = u4 ^ v4
            assert (h_meet & k_xor) == 0
            assert u4 + v4 == 2 * h_meet + k_xor
            s_orient = u4 & k_xor
            assert (s_orient & (~k_xor)) == 0
            assert (h_meet ^ s_orient) == u4 and (h_meet ^ (k_xor ^ s_orient)) == v4
            orient_bits_total += _popcount(k_xor)
    assert orient_bits_total == 512  # 256 pairs * average 2 differing bits = 512

    # 2. 1,023-Pair 5-Operator Record Transport & 880/1,023 Uncentered Affine Product Failures:
    # Evaluation Order: Under affine record R(x) = alpha*x + beta, subtract offset beta and invert
    # nonzero scale alpha FIRST before multiplying (`((R(x) - beta)*(R(y) - beta))/alpha + beta`);
    # multiplying R(x)*R(y) directly leaves defect (alpha - 1)*alpha*x*y + alpha*beta*(x + y) + beta*(beta - 1),
    # failing on all 880 / 1,023 nonzero pairs across the first 7 prime-base reptend blocks.
    prime_base_blocks = ((3, 2), (5, 3), (7, 10), (11, 6), (13, 15), (17, 91), (19, 21))
    total_pairs_1023 = 0
    unscaled_prod_failures = 0
    for p_mod, b_rad in prime_base_blocks:
        assert gcd(p_mod, b_rad) == 1
        for x_val in range(p_mod):
            q_x, r_x = divmod(b_rad * x_val, p_mod)
            for y_val in range(p_mod):
                total_pairs_1023 += 1
                q_y, r_y = divmod(b_rad * y_val, p_mod)
                # Exact divmod(b * (x + y), p) from (q_x, r_x) and (q_y, r_y):
                carry_add, rem_add = divmod(r_x + r_y, p_mod)
                assert divmod(b_rad * (x_val + y_val), p_mod) == (q_x + q_y + carry_add, rem_add)
                # Exact divmod((b*x) * (b*y), p) bilinear formula:
                u_sc = b_rad * x_val
                v_sc = b_rad * y_val
                carry_mul, rem_mul = divmod(r_x * r_y, p_mod)
                assert divmod(u_sc * v_sc, p_mod) == (
                    p_mod * q_x * q_y + q_x * r_y + q_y * r_x + carry_mul,
                    rem_mul,
                )
                # Unscaled multiplication R(x)*R(y) != R(x*y) where R(z) = b*z (since b >= 2):
                if u_sc * v_sc != b_rad * (x_val * y_val):
                    unscaled_prod_failures += 1
    assert total_pairs_1023 == 1023
    assert unscaled_prod_failures == 880  # sum((p - 1)^2 for p in (3,5,7,11,13,17,19)) = 880

    # 3. 7,680-Pair Cyclotomic Bitmask Overlap across bases b = 2..31:
    cyclotomic_pairs = 0
    distinct_prods_b2 = 0
    for b_base in range(2, 32):
        atoms = (b_base - 1, b_base + 1, b_base * b_base + b_base + 1, b_base * b_base - b_base + 1)
        assert atoms[0] + atoms[1] + atoms[3] == atoms[2]
        assert atoms[1] * atoms[3] - atoms[0] * atoms[2] == 2
        prods = []
        for mask_u in range(16):
            pr = 1
            for bit_j in range(4):
                if (mask_u >> bit_j) & 1:
                    pr *= atoms[bit_j]
            prods.append(pr)
        if b_base == 2:
            distinct_prods_b2 = len(set(prods))
            assert distinct_prods_b2 < 16  # b - 1 = 1 collapses masks differing in bit 0 (`8` distinct)
        if b_base == 10:
            assert prods[0b1011] == 9009 and prods[0b0100] == 111 and prods[0b1011] != prods[0b0100]
        for u_m in range(16):
            for v_m in range(16):
                assert prods[u_m] * prods[v_m] == prods[u_m ^ v_m] * (prods[u_m & v_m] ** 2)
                cyclotomic_pairs += 1
    assert cyclotomic_pairs == 7680

    _OPERATOR_TRANSPORT_CACHE = {
        "total_pairs_1023": total_pairs_1023,
        "unscaled_prod_failures": unscaled_prod_failures,
        "cyclotomic_pairs": cyclotomic_pairs,
        "distinct_prods_b2": distinct_prods_b2,
    }
    return _OPERATOR_TRANSPORT_CACHE


def _make_operator_transport_bespoke(op_kind: str):
    """Return a `bespoke_sections_fn` rendering verified prefix-carry unification, affine record
    transport (`880 / 1,023`), and cyclotomic overlap (`7,680` pairs) tailored to `op_kind`."""
    def _fn(
        ax_mod: Any,
        scene_cache: dict[str, dict[str, Any]],
        greek_op_cache: dict[str, dict[str, Any]],
        num_duel3_mod: Any,
    ) -> list[tuple[str, str]]:
        del ax_mod, scene_cache, greek_op_cache, num_duel3_mod
        facts = _get_operator_transport_facts()
        assert facts["total_pairs_1023"] == 1023 and facts["unscaled_prod_failures"] == 880
        assert facts["cyclotomic_pairs"] == 7680

        if op_kind in ("plus", "minus", "pipe", "caret"):
            heading = "16-Operation Prefix-Carry Unification & Support-Restricted Pair Orientation"
            body = "\n".join(
                [
                    "Over bitwise propagate $P = a \\oplus b$, generate $G = a \\mathbin{\\&} b$, and parallel Kogge–Stone prefix carry $C = \\mathrm{carry}(a, b)$, a single 4-mask selector unifies all Boolean gates with modular addition and subtraction:",
                    "",
                    "$$\\mathrm{CROSS}(L_p, L_g, L_c, L_n;\\, a, b) \\;=\\; (P \\mathbin{\\&} L_p) \\;\\oplus\\; (G \\mathbin{\\&} L_g) \\;\\oplus\\; \\bigl((C \\ll 1) \\mathbin{\\&} L_c\\bigr) \\;\\oplus\\; L_n.$$",
                    "",
                    "| Operation | Selector Masks `(Lp, Lg, Lc, Ln)` | Algebraic Formula | Carry / Complement Coupling |",
                    "|---|---|---|---|",
                    "| **Bitwise `XOR` (`^`)** | `(M, 0, 0, 0)` | $P = a \\oplus b$ | Zero carry mask (`Lc = 0`), linear over $\\mathbb{F}_2$ |",
                    "| **Bitwise `AND` (`&`)** | `(0, M, 0, 0)` | $G = a \\mathbin{\\&} b$ | Doubly occupied carry-generator seats |",
                    "| **Bitwise `OR` (`\\|`)** | `(M, M, 0, 0)` | $P \\oplus G = a \\mathbin{|} b$ | Disjoint union of single-bit $P$ and overlap $G$ |",
                    "| **Modular `ADD` (`+`)** | `(M, 0, M, 0)` | $P \\oplus (C \\ll 1) = (a + b) \\bmod 2^w$ | Prefix carry tree $C$ folded into bit $i + 1$ |",
                    "| **Modular `SUB` (`-`)** | `~CROSS(M, 0, M, 0; ~a, b)` | $\\lnot(\\lnot a + b) \\equiv a - b \\pmod{2^w}$ | Ones'-complement conjugation avoids extra `+1` chain |",
                    "",
                    "- **Support-Restricted Pair Orientation (`wt(k)` Bits)**: In $u + v = 2(u \\mathbin{\\&} v) + (u \\oplus v)$, shared meet $h = u \\mathbin{\\&} v$ and symmetric difference $k = u \\oplus v$ satisfy $h \\mathbin{\\&} k = 0$. Reconstructing the ordered pair $(u, v)$ requires **only** $\\mathrm{wt}(k)$ orientation bits $s = u \\mathbin{\\&} k \\subseteq k$ via $u = h \\oplus s$ and $v = h \\oplus (k \\oplus s)$ (`0` bits needed on agreed-`0` or agreed-`1` seats).",
                    "- **Evaluation Precedence (`evaluation order`) & Minimal Interface (`minimal interface`)**: Compute parallel prefix carry $C$ from $(P, G)$ **first** before masking $(C \\ll 1) \\mathbin{\\&} L_c$; gating before prefix propagation severs multi-bit carry chains. Across `1,023` pairs of the first `7` prime-base blocks `(3,2)..(19,21)`, `divmod(b(x+y), p)` transports additively via `(q_x + q_y + (r_x + r_y)//p, (r_x + r_y)%p)`, passing only the single carry bit `(r_x + r_y)//p in {0, 1}`.",
                ]
            )
            return [(heading, body)]

        heading = "Affine Record Transport (`880 / 1,023` Uncentered Failures) & `7,680`-Pair Cyclotomic Overlap"
        body = "\n".join(
            [
                "Across the first `7` prime-base blocks $(p, b) \\in \\{(3,2), (5,3), (7,10), (11,6), (13,15), (17,91), (19,21)\\}$ of the least-base reptend ladder ($\\sum p^2 = 9 + 25 + 49 + 121 + 169 + 289 + 361 = 1{,}023$ state pairs), Euclidean records $(q_x, r_x) = \\mathrm{divmod}(b x, p)$ transport all `5` binary operations (`+`, `*`, `-`, `gcd`, `min`) losslessly when centered, while exposing why naive affine/scaled multiplication fails:",
                "",
                "$$\\mathrm{divmod}\\bigl((b x)(b y),\\, p\\bigr) \\;=\\; \\Bigl(p q_x q_y + q_x r_y + q_y r_x + \\lfloor r_x r_y / p \\rfloor,\\; (r_x r_y) \\bmod p\\Bigr), \\qquad P(u)\\,P(v) \\;=\\; P(u \\oplus v)\\,P(u \\mathbin{\\&} v)^2.$$",
                "",
                f"- **Uncentered / Unscaled Product Defect (`{facts['unscaled_prod_failures']} / {facts['total_pairs_1023']}` Nonzero Pairs)**: Under any affine coding $R(x) = \\alpha x + \\beta$ ($\\alpha \\ne 1$ or $\\beta \\ne 0$, such as $R(x) = b x$ with $b \\ge 2$), multiplying encoded records directly gives $R(x)R(y) - R(xy) = \\alpha(\\alpha - 1)xy + \\alpha\\beta(x + y) + \\beta(\\beta - 1)$, failing on all $\\sum (p - 1)^2 = \\mathbf{{{facts['unscaled_prod_failures']} / {facts['total_pairs_1023']}}}$ nonzero pairs (`0` failures only on the `143` zero-absorber pairs where $x = 0$ or $y = 0$ at $\\beta = 0$).",
                f"- **`{facts['cyclotomic_pairs']:,}`-Pair Cyclotomic Bitmask Overlap (`b = 2..31`)**: Over the 4-atom cyclotomic tuple $A(b) = (b - 1,\\, b + 1,\\, b^2 + b + 1,\\, b^2 - b + 1)$, additive subset sums collide in **every** base ($A_0 + A_1 + A_3 = A_2$, corresponding to mask `11 = 0b1011` colliding with `4 = 0b0100`, while $A_1 A_3 - A_0 A_2 = 2$), whereas subset products satisfy $P(u)P(v) = P(u \\oplus v)P(u \\mathbin{{\\&}} v)^2$ across all `30 x 256 = 7,680` pairs—separating `P(11) = 9009 != 111 = P(4)` at $b = 10$ while collapsing to `{facts['distinct_prods_b2']}` distinct values at $b = 2$ where $A_0(2) = 1$ is a multiplicative unit.",
                "- **Which products need separate names?** The encoded product is $\\alpha^{-1}(R(x)-\\beta)(R(y)-\\beta)+\\beta$ for invertible $\\alpha$. The quotient calculation instead retains $q_x r_y + q_y r_x + \\lfloor r_x r_y / p \\rfloor$. For masks the minimum depends on the radix and the information requested.",
                "",
                "Allow any $n\\ge1$ labelled masks with all four positions independently available. Write $k_i$ for the number containing position $i$. The product is $\\prod_i A_i^{k_i}$. All count vectors in $0,\\ldots,n$ per position occur. For two masks, XOR marks count one and intersection marks count two. Across all masks, the number of distinct products, hence the smallest alphabet for the product alone, is",
                "",
                "| Radix | Independent exponents | Products | At two masks |",
                "|---|---|---:|---:|",
                "| 2 | $k_1+k_3,k_2$ | $(2n+1)(n+1)$ | 15 |",
                "| 3 | $k_0+2k_1,k_2,k_3$ | $(3n+1)(n+1)^2$ | 63 |",
                "| Every integer $b\\ge4$ | All four counts | $(n+1)^4$ | 81 |",
                "",
                "At two the factors are 1,3,7,3. At three they are 2,4,13,7. The combined exponents fill their indicated ranges without gaps. For $b\\ge4$ the quadratic factors are odd and coprime since their difference is $2b$ and each is prime to $b$. Substitution at $b=1,-1$ shows that each shares with either linear factor at most a divisor of 3. When divisible by 3 it equals 3 modulo 9 by expansion at the corresponding sign. Each exceeds 3, so it has a prime absent from all other factors. Its exponent is forced. The remaining factors differ by two. Equality of positive powers would require identical prime supports contained in $\\{2\\}$, and the only powers of two differing by two are 2 and 4. Thus all four counts are necessary.",
                "",
                "Even when the counts are unique, $\\prod_i\\binom{n}{k_i}$ assignments of positions to labelled masks remain. At two masks, moving a singly present bit to the other mask preserves every product in every radix. Requiring those same masks again in another operation can distinguish the assignments.",
            ]
        )
        return [(heading, body)]

    return _fn


EXTERNAL_SPEC_BESPOKE_UPGRADES: dict[str, dict[str, Any]] = {
    "CONCEPT-PRCT": {
        "bespoke_sections_fn": _bespoke_concept_prct_sections,
        "sec4_heading_body": "Anchor Ambiguity Resolution, Null-Place Contingency & Boundary Conditions",
        "sec5_heading_body": "Related Dossiers, Sequence Bridges & Self-Check Verification",
        "extra_nonclosure_note": (
            "Whenever exactly three of the four 2-observation contingency cells $(F_\\varnothing, F_{\\{1\\}}, F_{\\{0\\}}, F_{\\{0,1\\}})$ are inhabited "
            "(either $U_2 = \\lvert F_{\\{0\\}}\\rvert = 0$ under strict refinement or $E_{12} = \\lvert F_{\\{0,1\\}}\\rvert = 0$ under full union cover), "
            "Lagrange's theorem on $\\mathbb{F}_2^2$ forbids subgroup closure under symmetric difference (`xor_gap = 1`). "
            "Across $n$-hop trajectories on $[2^r-1, 2^r-1-r, 3]$, nonlinear coset leaders $\\ell_r$ require the Schreier projective-line zipper "
            "$\\kappa_r(s, t) = \\ell_r(s) \\oplus \\ell_r(t) \\oplus \\ell_r(s \\oplus t) \\in \\ker H_r$ (`4,680 / 4,680` associator triples across $r = 1..4$; `192 = 16 x 12` basin syndrome weight at $r = 3$)."
        ),
        "extra_questions": (
            (
                "**Non-Boolean Disagreement-Signature Gap (`xor_gap > 0`)**: Why do `alphabet_encoding_return` `(1, 1, 0, 115)` and `quantum_context_return` `(1, 4, 2, 0)` fail symmetric-difference (`XOR`) closure while `admission_joint_parameters` `(1, 1, 1, 1)` and `holonomy_not_emission` `(1, 3, 0, 0)` satisfy `xor_gap = 0`?",
                "Every subgroup of $\\mathcal{P}(\\{0, 1\\}) \\cong \\mathbb{F}_2^2$ has cardinality $1, 2,$ or $4$ — never $3$. When $U_2 = \\lvert F_{\\{0\\}}\\rvert = 0$ (`alphabet_encoding_return`), $\\{1\\} \\triangle \\{0, 1\\} = \\{0\\}$ is missing; when $E_{12} = \\lvert F_{\\{0,1\\}}\\rvert = 0$ (`quantum_context_return`), $\\{1\\} \\triangle \\{0\\} = \\{0, 1\\}$ is missing (`xor_gap = 1`). By contrast, `admission_joint_parameters` inhabits all $4$ cells and `holonomy_not_emission` inhabits the 2-element subgroup $\\{\\varnothing, \\{1\\}\\}$ (`xor_gap = 0`).",
            ),
            (
                "**Six Cross-Domain Tomography Witnesses (`w1..w6`)**: What is the exact integer tuple `(w1, w2, w3, w4, w5, w6)`, and which four international technical standards do those six witnesses connect?",
                "`(w1, w2, w3, w4, w5, w6) = (1, 0, 2, 1, 10, 3)`, connecting `ISO/IEC 40314 (MathML)` (`w1 = 1 -> w2 = 0` `<msup>` homograph resolved by `<semantics>` Content AST), `ISO 80000-2` (`w3 = 2` bilinear posture/operand transport defect and `w4 = 1` hidden 1D posture kernel), `ISO/IEC 19775 (X3D)` (`w5 = 10` metric triangle/frustum excess despite 1-cocycle loop closure), and `ISO 10303 (STEP B-Rep)` (`w6 = 3` disjunctive route assignments narrowed by `[A | B | C]` datum precedence).",
            ),
            (
                "**Multi-Hop Schreier Projective-Line Zipper & `192 = 16 x 12` Equipartition**: Why must multi-hop decoding accumulate $S_{i-1} = \\bigoplus_{j < i} s_j$ before applying $\\kappa_r(S_{i-1}, s_i)$, and how do syndromes partition at $r = 3$?",
                "Because single-bit coset leaders $\\ell_r(s) = e_s$ are nonlinear ($\\ell_r(s) \\oplus \\ell_r(t) \\oplus \\ell_r(s \\oplus t) = \\kappa_r(s, t)$ is a weight-`3` Fano-line codeword whenever $s, t, s \\oplus t \\ne 0$), omitting $\\kappa_r(S_{i-1}, s_i)$ drops a codeword in $\\ker H_r$; $\\kappa_r$ satisfies 2-cocycle associativity across all `4,680 / 4,680` triples for $r = 1..4$. At $r = 3$, total syndrome weight `3 * 2^6 = 192` splits evenly as `192 = 16 x 12` across the `16` basins, syndromes split along the parity membrane `{0, 3, 5, 6}` vs. `{1, 2, 4, 7}`, and `(7, 93, 120)` pack `3 x 8 = 24` disjoint radius-1 states.",
            ),
        ),
    },
    "CONCEPT-4096-COMPLETION": {
        "bespoke_sections_fn": _bespoke_concept_4096_sections,
        "extra_nonclosure_note": (
            "In the `256 x 16B = 4096B` shared-page routing realization (`0x000..0xFF0`), bit-selective coset-leader updates "
            "`(slot & ~aft) | (src & aft)` (`aft = ell(H(delta))`, `un = delta ^ aft`) touch `0` bits on all `16` equilibrium codewords "
            "and `1` bit on all `112` off-codeword states, whereas unmasked byte writes clobber `7 - wt(aft)` concurrent peer bits."
        ),
        "extra_questions": (
            (
                "**Syndrome-Masked `4096 = 256 x 16B` Shared-Page Routing**: How does decomposing $\\delta = \\mathrm{un} \\oplus \\mathrm{aft}$ ($\\mathrm{aft} = \\ell(H(\\delta)),\\; \\mathrm{un} \\in \\ker H$) prevent concurrent peer overwrite across the `256` 16-byte page slots `0x000..0xFF0`?",
                "The codeword center $\\mathrm{un} \\in \\ker H$ (`16` codewords) selects the 16-byte slot nibble `nib(un)` (`0x0YX0`), while the coset leader $\\mathrm{aft} = \\ell(H(\\delta))$ masks the bit-selective merge `(slot & ~aft) | (src & aft)`. At equilibrium ($H(\\delta) = 0$, `16` states), `aft = 0` touches `0` bits; off equilibrium (`112` states), `wt(aft) = 1` writes only the single displaced seat while leaving all `6` peer bits intact.",
            ),
        ),
    },
    "CONCEPT-LOG": {
        "bespoke_sections_fn": _bespoke_concept_log_sections,
        "extra_nonclosure_note": (
            "Over the 7-axis SI exponent lattice $\\mathbb{Z}^7$ `(s, m, kg, A, K, mol, cd)`, projecting onto integer log-exponents FIRST "
            "isolates the exact Planck-eliminating nullvector `(1, 4, 1, 1, -4, -2, -1)` yielding $15\\sigma_{\\mathrm{SB}} e^4 m_{\\mathrm{e}} c = 16\\pi^5 k_{\\mathrm{B}}^4 \\varepsilon_0^2 R_\\infty$ (`mol` and `cd` orthogonal)."
        ),
        "extra_questions": (
            (
                "**Seven-Axis SI Lattice & Planck Elimination**: Why must constants be projected onto $\\mathbb{Z}^7$ $(\\mathrm{s}, \\mathrm{m}, \\mathrm{kg}, \\mathrm{A}, \\mathrm{K}, \\mathrm{mol}, \\mathrm{cd})$ before eliminating $h$ between $\\sigma_{\\mathrm{SB}}$ and $R_\\infty$?",
                "Both $\\sigma_{\\mathrm{SB}} = \\frac{2\\pi^5 k_{\\mathrm{B}}^4}{15 h^3 c^2}$ and $R_\\infty = \\frac{m_{\\mathrm{e}} e^4}{8\\varepsilon_0^2 h^3 c}$ carry $h^{-3}$; integer kernel reduction in $\\mathbb{Z}^7$ isolates the unique primitive exponent vector `(1, 4, 1, 1, -4, -2, -1)` on $(\\sigma_{\\mathrm{SB}}, e, m_{\\mathrm{e}}, c, k_{\\mathrm{B}}, \\varepsilon_0, R_\\infty)$ cleanly separated from the exact rational/transcendental prefactor ratio $(2\\pi^5/15)/(1/8) = 16\\pi^5/15$, giving $15\\sigma_{\\mathrm{SB}} e^4 m_{\\mathrm{e}} c = 16\\pi^5 k_{\\mathrm{B}}^4 \\varepsilon_0^2 R_\\infty$.",
            ),
        ),
    },
    "OP-STAR": {
        "bespoke_sections_fn": _make_operator_transport_bespoke("star"),
    },
    "OP-AMPERSAND": {
        "bespoke_sections_fn": _make_operator_transport_bespoke("ampersand"),
    },
    "OP-PIPE": {
        "bespoke_sections_fn": _make_operator_transport_bespoke("pipe"),
        "extra_nonclosure_note": (
            "In `CROSS(Lp, Lg, Lc, Ln; a, b)`, bitwise union `a | b` corresponds to `(M, M, 0, 0)` ($P \\oplus G = (a \\oplus b) \\oplus (a \\mathbin{\\&} b)$): "
            "evaluating `|` alone absorbs the overlap mask $G = a \\mathbin{\\&} b$ into singly occupied bits unless `a & b` is retained alongside `a | b`."
        ),
    },
    "OP-SEMICOLON": {
        "bespoke_sections_fn": _make_operator_transport_bespoke("semicolon"),
        "extra_nonclosure_note": (
            "Sequential staging `f ; g` is non-commutative whenever affine centering $R(x) = \\alpha x + \\beta$ precedes or follows bilinear multiplication: "
            "multiplying before uncentering fails on `880 / 1,023` nonzero pairs across the first `7` prime-base reptend blocks."
        ),
    },
}


def enrich_concept_or_operator_spec(spec: dict[str, Any]) -> dict[str, Any]:
    """Attach bespoke section builders and verification upgrades to external specs (such as `CONCEPT-PRCT`,
    `CONCEPT-4096-COMPLETION`, `CONCEPT-LOG`, `OP-PIPE`, and `OP-SEMICOLON`) idempotently without mutating
    the source tuple or duplicating sections."""
    role_id = spec.get("id", "")
    override = EXTERNAL_SPEC_BESPOKE_UPGRADES.get(role_id)
    if not override:
        return spec
    merged = dict(spec)
    for k_str in ("sec1_title", "sec2_title", "sec3_title", "sec4_heading_body", "sec5_heading_body"):
        if k_str in override and not merged.get(k_str):
            merged[k_str] = override[k_str]
    if "extra_nonclosure_note" in override:
        cur_note = merged.get("extra_nonclosure_note", "").strip()
        add_note = override["extra_nonclosure_note"].strip()
        if not cur_note:
            merged["extra_nonclosure_note"] = add_note
        elif add_note not in cur_note:
            merged["extra_nonclosure_note"] = f"{cur_note} {add_note}"

    existing_fn = merged.get("bespoke_sections_fn")
    override_fn = override.get("bespoke_sections_fn")
    if callable(override_fn):
        if callable(existing_fn) and existing_fn is not override_fn:
            def _combined_fn(ax_m: Any, sc_c: dict[str, dict[str, Any]], gop_c: dict[str, dict[str, Any]], nd3_m: Any) -> list[tuple[str, str]]:
                base_list = list(existing_fn(ax_m, sc_c, gop_c, nd3_m))
                seen_titles = {h for h, _ in merged.get("bespoke_sections", ())} | {h for h, _ in base_list}
                for h_new, b_new in override_fn(ax_m, sc_c, gop_c, nd3_m):
                    if h_new not in seen_titles:
                        base_list.append((h_new, b_new))
                return base_list
            merged["bespoke_sections_fn"] = _combined_fn
        else:
            merged["bespoke_sections_fn"] = override_fn

    if "extra_questions" in override:
        cur_qs = list(merged.get("extra_questions", ()))
        seen_q = {q for q, _ in cur_qs}
        for q_new, a_new in override["extra_questions"]:
            if q_new not in seen_q:
                cur_qs.append((q_new, a_new))
        merged["extra_questions"] = tuple(cur_qs)
    return merged


# ============================================================================
# 1. THE 13 SYMBOLIC / PUNCTUATION OPERATOR SPECIFICATIONS
# ============================================================================

OPERATOR_DOSSIER_SPECS: tuple[dict[str, Any], ...] = (
    {
        "id": "OP-PAREN",
        "filename": "OP_01_PAREN_ENCLOSURE_DOSSIER.md",
        "symbol_display": "`()` / `)(`",
        "glyphs": ("(", ")"),
        "name": "Parenthesis Enclosure, Associator Boundary & Adjacent Scope Seam",
        "operator_atlas_ids": "bracket enclosure, ordered composition, cycle, path/route, and `{3, 6, 9}` layer-break cuts",
        "primary_scenes": (
            "interaction_constitution:join_projection_order",
            "magnetic:nonlinear_feedforward_composes",
            "interaction_constitution:alphabet_encoding_return",
        ),
        "greek_interlocks": "`Delta` (coboundary grouping), `Theta_total` (enclosed tuple sum), `Pi_prod` / `Sigma_sum`",
        "latin_counterparts": "`LAT-C` (enclosed conservative storage & Catalan brackets), `LAT-J` (join-versus-projection order), `LAT-O` (output channel tuple), `LAT-G` (gauge loop closure), `CONCEPT-EQUIPOISE` (`{3, 6, 9}` layer-break cuts)",
        "bound_carrier": (
            "Expression trees, ordered multi-step transition routes $K$ (`join_projection_order` $|K|=5$ and `nonlinear_feedforward_composes` $|K|=30$), "
            "and the 10-slot `[10,6,4]` $\\leftrightarrow$ `[8,4,4]` $\\leftrightarrow$ `[7,4,3]` equilibrium carrier partitioned into three bracketed intervals "
            "`[0, 1, 2]`, `[4, 5]`, `[7, 8]` at the `{3, 6, 9}` layer-break cuts."
        ),
        "bound_quotient": (
            "Evaluated outer endpoint $q_{()}(E)$ after collapsing the enclosed sub-expression `( ... )` into its scalar or vector result, "
            "or layer-stratum index across the three `{3, 6, 9}` breaks."
        ),
        "bound_section": (
            "Canonical flat/direct unparenthesized evaluation route `('direct', start, displacement)`, "
            "or the 7-slot floor section $V = \\{0, 1, 2, 4, 5, 7, 8\\}$ contained within the three layer intervals."
        ),
        "bound_void": (
            "The associator / commutator / intermediate-waypoint defect $\\mathrm{Assoc}(A,B,C) = (A B) C - A (B C)$, "
            "the projector excursion $P B A P - (P B P)(P A P) = P B Q A P$ ($Q = I - P$), the split waypoint record "
            "`(endpoint(start, step), endpoint(start+step, step))`, and the three omitted cut positions $C = \\{3, 6, 9\\}$ "
            "where $\\beta(7, 10; x) = \\lfloor 3x/7 \\rfloor$ increments across structural layers."
        ),
        "exaptation_from_whole": (
            "In any non-associative or non-commutative system—such as floor-before-dilation $\\lfloor b\\lfloor x/m\\rfloor\\rfloor \\ne \\lfloor b x/m\\rfloor$, "
            "non-commuting projectors $P_z P_x \\ne P_x P_z$, or `nonlinear_feedforward_composes` ($|K|=30$)—evaluation order produces a non-zero intermediate boundary residual whenever operations fail to commute. "
            "Parentheses `()` and the inverted pair `)(` arise directly from that order sensitivity and layer segmentation:\n"
            "1. **Scope Enclosure vs. Adjacent Boundary Seam**: Opening `(` / `[` marks a local boundary inside the ambient domain, while the inverted pair `)(` / `][` marks the **external seam between two adjacent enclosed scopes** `(A)(B)` or `[A][B]`—the exact complementary gap $Q = I - P$ across which juxtaposed blocks interact.\n"
            "2. **Three Layer Cuts `{3, 6, 9}` in `[10,6,4]` $\\leftrightarrow$ `[8,4,4]` $\\leftrightarrow$ `[7,4,3]`** ([`CONCEPTS/EQUIPOISE_DOSSIER.md`](dossier://CONCEPTS/EQUIPOISE_DOSSIER.md)): The three omitted cuts `3, 6, 9` (at normalized fractions `1/3, 2/3, 1`) separate `[0, 1, 2]` (shift $\\beta = 0$) at **`3`**, `[4, 5]` (shift $\\beta = +1$) at **`6`**, and `[7, 8]` (shift $\\beta = +2$) at **`9`** across consecutive structural layers.\n"
            "3. **Associahedral Non-Parentage & All-Splits Seam-Carry Law**: Across any binary/ternary run $r$ of length $m \\ge 2$, every interior bracketing $r = (a)(b)$ yields the identical whole displacement $\\Delta_r = \\Delta_a + \\Delta_b + \\mu_a \\eta + \\mu_b \\xi$ ($\\eta = \\lfloor u_r / W_a \\rfloor$, $\\xi = \\lfloor v_r / M_b \\rfloor$, interior seam $v_a + M_a \\eta = u_b + W_b \\xi$); across all `11,098` cuts of the `789` first crossings ($3 \\le m \\le 16$), $\\Delta_a > 0$ never occurs (`0`), neither part descends in `2,115` cuts, and suffix seam carry $\\mu_b \\xi$ is the largest positive term in `10,701 / 11,098` cuts (`96.4%`).\n"
            "4. **Evaluation Precedence (`evaluation order`) & Minimal Seam Interface (`minimal interface`)**: Under any affine record coding $R(x) = \\alpha x + \\beta$, parenthesizing centering `(R(x) - beta)` **first** before bilinear multiplication avoids the `880 / 1,023` nonzero-pair uncentered product defect across the first `7` prime-base reptend blocks; across any run cut `(a)(b)`, the minimal lossless seam interface is the single shared interior waypoint $v_a + M_a \\eta = u_b + W_b \\xi$."
        ),
        "exaptation_to_siblings": (
            "When `(A)` collapses its interior to a single endpoint (Observation 1), the discarded internal parse tree or split-step history "
            "(Observation 2 in `nonlinear_feedforward_composes`) stands paired with `,` (`OP-COMMA`, tuple separator and `{3, 6, 9}` layer-break delimiter), "
            "`:` (`OP-COLON`, slice/type binder), `-` (`OP-MINUS`, commutator/associator difference), and `CONCEPT-EQUIPOISE`."
        ),
        "selective_null": (
            "On parenthesized binary trees (enumerated by Catalan numbers $C_n = \\frac{1}{n+1}\\binom{2n}{n}$), endpoint evaluation $C_{()}$ annihilates all internal re-bracketings "
            "(Mac Lane associativity moves) whenever the operation is associative ($C_{()} B_{\\mathrm{assoc}} = 0$). "
            "In `nonlinear_feedforward_composes` ($|K|=30$), Observation 1 $(\\Delta \\lambda, \\Delta E)$ merges `'direct'` `(start, 2*step)` and `'split'` "
            "`((start, step), (start+step, step))` ($|H(p)| = 2$, unresolved aliases $U = 1$, resolution span $M = 29$); "
            "adjoining Observation 2 restores the split waypoint history and resolves all 30 states to singletons ($|H(\\Omega)| = 1, U = 0$)."
        ),
        "countercorollary_law": (
            "In 7-bit ASCII (`(` = `0x28` = `40` = `0b0101000`, `)` = `0x29` = `41` = `0b0101001`), the opening and closing parentheses differ by the unit least-significant-bit flip `0x28 ^ 0x29 = 0x01`, "
            "while their 7-bit bitwise complements are `0x7F ^ 0x28 = 0x57` (`'W'`, double-`V`) and `0x7F ^ 0x29 = 0x56` (`'V'`, linked to [`VINCULUM/VINCULUM_DOSSIER.md`](dossier://VINCULUM/VINCULUM_DOSSIER.md), where the horizontal vinculum bar plays the same grouping role as parentheses). "
            "On the 10-slot carrier `{0..9}`, the indicator of the 7 attained positions $V = \\{0, 1, 2, 4, 5, 7, 8\\}$ and the indicator of the 3 omitted cut positions $C = \\{3, 6, 9\\}$ sum modulo 2 to the full carrier indicator: "
            "$\\mathbf{1}_V \\oplus \\mathbf{1}_C = \\mathbf{1}_{\\{0..9\\}}$."
        ),
        "are_oeis": "Catalan numbers $C_n = \\frac{1}{n+1}\\binom{2n}{n}$ (counting matched `()` enclosures and binary bracketings), Motzkin path counts $M_n = \\sum_{k=0}^{\\lfloor n/2\\rfloor}\\binom{n}{2k}C_k$, and balanced binary Dyck words",
        "not_oeis": "Unconstrained central binomial lattice walks $\\binom{2n}{n}$ before subtracting the $\\binom{2n}{n+1}$ reflection-violating `)(` walks via André's reflection principle ($C_n = \\binom{2n}{n} - \\binom{2n}{n+1}$)",
        "bespoke_sections_fn": _bespoke_op_paren_all_splits_seam_carry,
        "extra_nonclosure_note": (
            "Across any parity run $r = (a)(b)$ of length $m \\ge 2$, the All-Splits Seam-Carry identity $\\Delta_r = \\Delta_a + \\Delta_b + \\mu_a \\eta + \\mu_b \\xi$ holds identically at every cut "
            "(across `11,098` cuts of the `789` first crossings for $3 \\le m \\le 16$, `2,115` cuts have $\\Delta_a \\le 0$ and $\\Delta_b \\le 0$ while $\\Delta_r \\ge 1$, and `10,701` are led by $\\mu_b \\xi$); "
            "`WHETHER` scope guard: exact identity proved at all finite lengths, whereas a uniform lower bound across $m \\to \\infty$ remains open."
        ),
        "extra_questions": (
            (
                "**All-Splits Seam-Carry Law (`11,098` Cuts Across `789` First Crossings)**: Why is no single bracketing $r = (a)(b)$ the mathematical parent of the others, and what drives descent across the `11,098` cuts for $3 \\le m \\le 16$?",
                "Every interior cut $r = a b$ ($1 \\le \\lvert a\\rvert < m$) satisfies $\\Delta_r = \\Delta_a + \\Delta_b + \\mu_a \\eta + \\mu_b \\xi$ across the shared interior seam $v_a + M_a \\eta = u_b + W_b \\xi$ ($\\eta = \\lfloor u_r / W_a \\rfloor$, $\\xi = \\lfloor v_r / M_b \\rfloor$). Across all `11,098` cuts of the `789` first crossings ($3 \\le m \\le 16$), the prefix's own least start never descends (`0`), neither part descends in `2,115` cuts while $\\Delta_r \\ge 1$, and suffix carry $\\mu_b \\xi$ is the largest positive term in `10,701 / 11,098` cuts (`96.4%`); uniform lower bounds as $m \\to \\infty$ remain open.",
            ),
        ),
    },
    {
        "id": "OP-MINUS",
        "filename": "OP_02_MINUS_SUB_DIFF_DOSSIER.md",
        "introduction": r"""## 1. Misunderstanding Addressed, Intuition & Concrete Witness

- **Misunderstanding Addressed:** Treating a differential reading `signal - reference - path` as an absolute potential, or multiplying an affine-biased record `R(x) = alpha*x + beta` by `a` *before* subtracting `beta` (`a*R(x) - beta` vs. `a*(R(x) - beta)`).
- **Space Bridged:** Between a floating differential voltage (`U <= 18` aliases) and its pinned ground `(signal, reference)`, and between complement-conjugated subtraction `~ADD(~a, b)` and affine centering `R(x) - beta`.
- **Concrete Picture (`Floating Voltmeter` & `880 / 1,023` Affine Defect):**
  1. Measuring `signal - reference - path = 0` on `common_reference_return` (`|K| = 125`) leaves `19` states sharing reading `0` (`U = 18` aliases) until `(signal, reference)` pins ground (`(-2, -2)` vs `(-2, -1)`).
  2. In `a*(R(x) - beta) = a*alpha*x`, centering first kills `beta` cleanly; multiplying first (`a*R(x) - beta`) leaves the nonzero defect `(a - 1)*beta`, failing on `880 / 1,023` nonzero prime-base reptend pairs.
- **Reason:** Subtraction annihilates common-mode shifts `(x, y) -> (x + c, y + c)`, while `a` scales `beta` unless `beta` is subtracted first.
- **Failing Twin:** Scaling before centering leaves `(a - 1)*beta != 0` (`880 / 1,023` pairs); masking carry before Kogge–Stone propagation severs multi-bit borrows.
- **7-Bit Complement & Parity Geometry:** `0x2D` (`'-'`) $\oplus \mathtt{0x7F} = \mathtt{0x52}$ (`'R'`; `45 + 82 = 127`, bit-weights `4 + 3 = 7`) — fixed-width bitwise duality, distinct from carrier exclusion ($E = 106$).""",
        "symbol_display": "`-`",
        "glyphs": ("-",),
        "name": "Directed Difference, Unary Negation, Prefix-Complement Subtraction & Coboundary",
        "operator_atlas_ids": "subtraction (`-`), set difference, finite difference, boundary, coboundary, and section residual",
        "primary_scenes": (
            "magnetic:common_reference_return",
            "interaction_constitution:thermochemical_sign",
            "magnetic:section_independent_calibration",
        ),
        "greek_interlocks": "`Delta` (`(b-a, c-b, a-c)`), `Eta_unit` (`(-x) mod 2^w = ((2^w-1)^x + 1) mod 2^w`), `chi` (`2*kappa - 1`)",
        "latin_counterparts": "`LAT-D` (directed coboundary difference), `LAT-N` (additive negation), `LAT-R` (section residual $x - s(q(x))$), `LAT-V` (differential potential)",
        "bound_carrier": "Ordered state pairs $(x, y)$ or triples `(signal, reference, path)` in `common_reference_return` ($|K|=125$), and weak-composition rows $\\nu$ under the signed profile $D(h) = \\sum_{r \\ge m-h} \\nu(r) - \\sum_{r < m-h} \\nu(r)$.",
        "bound_quotient": "Directed difference $q_-(x, y) = y - x$, or differential reading `signal - reference - path`.",
        "bound_section": "Zero-reference section $s(d) = (0, d)$ anchoring the subtracted reference at `0`.",
        "bound_void": "The omitted common-mode translation / reference ground $x$ (or `(signal, reference)` in `common_reference_return`, and total mass $N = D(m)$ in $D(h) - D(h-1) = 2\\nu(m-h)$).",
        "exaptation_from_whole": (
            r"""Across discrete composition profiles and fixed-width arithmetic (`|K(op)| = 27` for `Delta`, `|K(op)| = 62` for `Eta_unit`), distinguish three mechanisms:
1. **Unit-Shift & Signed-Cut Recovery**: Subtracting `1` from positive compositions $\alpha \in \mathbb{Z}_{>0}^m$ produces zero-capable weak compositions $\nu(r) = \alpha_r - 1$; subtracting the prefix sum $\sum_{r < m-h} \nu(r)$ from the suffix sum $\sum_{r \ge m-h} \nu(r)$ yields $D(h) = 2\sum_{r \ge m-h} \nu(r) - N$, whose adjacent difference $D(h) - D(h-1) = 2\nu(m-h)$ recovers every histogram entry without dividing by $m$.
2. **Modular Two's-Complement & Prefix-Conjugated Subtraction**: In `Eta_unit`, modular negation $(-x) \bmod 2^w$ splits into ones'-complement bitwise inversion `(2^w - 1) ^ x` plus unit carry `+1`; in the 16-op prefix-carry selector $\mathrm{CROSS}(L_p, L_g, L_c, L_n;\, a, b) = (P \mathbin{\&} L_p) \oplus (G \mathbin{\&} L_g) \oplus ((C \ll 1) \mathbin{\&} L_c) \oplus L_n$, modular subtraction $(a - b) \bmod 2^w = \lnot\mathrm{CROSS}(M, 0, M, 0;\, \lnot a, b)$ conjugates `a` by ones'-complement **first** before running the prefix-carry adder.
3. **Affine Centering Before Multiplication (`880 / 1,023` Defect Prevention)**: Under any affine record $R(x) = \alpha x + \beta$, the two orders differ by $(a-1)\beta$. In a field they agree exactly when $a=1$ or $\beta=0$; the reported nonzero defect corrupts `880 / 1,023` nonzero pairs across the first `7` prime-base reptend blocks (`minimal interface`: retain `(reference, scale)` alongside differential readings)."""
        ),
        "exaptation_to_siblings": (
            r"""Because directed subtraction $y - x$ annihilates any common translation $(x, y) \mapsto (x + c, y + c)$, the omitted common-mode fiber defines the invariant reference ground needed by `+` ([`OP-PLUS`](OP_03_PLUS_ADD_SUM_DOSSIER.md), `Theta_total` $a+b+c$) and [`LAT-G`](../FIELDS/04_NUMERALS_AND_CODES/LAT_G_DOSSIER.md) (`grounded_harmonic_offset`, where $d_n = y_{n+1} - y_n$ cancels $g$ to isolate $\chi$, and then recovers $g$).

### How much information does grouping carry?

Keep n ordered independent integer arguments, n≥2, and only binary minus signs between them. Vary every full binary grouping while retaining the order. Each evaluation is a signed sum: signs are the parity of right-subtree traversals. Its first coefficient is +1 and the second −1 (the first split separating these adjacent leaves puts the latter on the right; earlier traversals are left). Every remaining sign can be chosen freely.

For the constructive converse, begin at the first argument. At each requested negative coefficient start a block and include all following positive coefficients up to the next negative. Left-associate subtraction within that block; subtract the grouped blocks from the first argument, left-associatively. This gives exactly the requested linear sum. Distinct signatures are distinct functions of independent integer arguments (vary one argument). Even the single test tuple $(1,3,9,\ldots,3^{n-1})$ distinguishes them: in a difference of two signatures the leading nonzero power exceeds the sum of the lower ones.

Thus there are exactly $2^{n-2}$ different evaluations as functions, and exactly n−2 bits suffice and are necessary for an arbitrary fixed-width code of a grouping that must recover the evaluation for all argument assignments. Actual grouping has $C_{n-1}=\binom{2n-2}{n-1}/n$ possibilities: splitting after each possible left subtree gives the Catalan recurrence. For n=4, $a-(b-(c-d))$ and $(a-(b-c))-d$ have the same signed function though they are different parses. Addition has just one function for every n by associativity. Equal numeric arguments or characteristic two can further collapse the evaluation scene. The mathematical role of parentheses is not a universal bit cost attached to their glyphs."""
        ),
        "selective_null": (
            "On any vector space or abelian group, the difference operator $C_- = \\begin{pmatrix} -1 & 1 \\end{pmatrix}$ annihilates the diagonal common-mode subspace $B_{\\mathrm{diag}} = \\begin{pmatrix} 1 \\\\ 1 \\end{pmatrix}$ ($C_- B_{\\mathrm{diag}} = 0$). "
            "In `common_reference_return` ($|K|=125$), Observation 1 (`signal - reference - path`) applies $C_- = \\begin{pmatrix} 1 & -1 & -1 \\end{pmatrix}$, annihilating the 2D plane $\\mathrm{span}((1,1,0)^T, (1,0,1)^T)$ ($|H(p)| \\in [1, 19]$, unresolved aliases $U \\in [0, 18]$, $M = 124$); "
            "adjoining Observation 2 `(signal, reference)` resolves every fiber to a singleton ($|H(\\Omega)| = 1, U = 0$)."
        ),
        "countercorollary_law": (
            r"""ASCII `-` (`0x2D` = `45` = `0b0101101`) is one of the **8 codewords of the shared `[7,3,3]` code core** `{0, 25, 45, 52, 75, 82, 102, 127}`, meaning its syndrome is `0` in **both** the standard `[7,4,3]` Hamming code and the cyclic `[7,4,3]` Hamming code. Its 7-bit bitwise complement `0x7F ^ 0x2D = 0x52` (`82` = `'R'`, Return) lies in the same shared `[7,3,3]` core (`45 + 82 = 127`), so their **codes** form a complementary pair; the arithmetic roles require the separately declared operation."""
        ),
        "are_oeis": "Canonical alternating signed integers $a_n = (-1)^{n+1}\\lfloor(n+1)/2\\rfloor$ ($0, 1, -1, 2, -2, \\dots$), non-divisor count $n - \\tau(n)$, and Euler cototient $n - \\varphi(n)$",
        "not_oeis": "Constant all-ones sequence $1, 1, 1, \\dots$ (annihilated by finite difference $\\Delta$) and cumulative positive integers $n = \\sum_{k=1}^n 1$ (antidifference inverse of $\\Delta$)",
        "bespoke_sections_fn": _make_operator_transport_bespoke("minus"),
        "extra_nonclosure_note": (
            "Ones'-complement conjugation $\\lnot(\\lnot a + b) \\equiv a - b \\pmod{2^w}$ requires complementing $a$ FIRST before prefix-carry propagation; "
            "under affine coding $R(x) = \\alpha x + \\beta$, omitting subtraction of $\\beta$ before multiplication fails on `880 / 1,023` nonzero reptend-block pairs."
        ),
    },
    {
        "id": "OP-PLUS",
        "filename": "OP_03_PLUS_ADD_SUM_DOSSIER.md",
        "symbol_display": "`+`",
        "glyphs": ("+",),
        "name": "Addition, Direct Sum, Positional Shift, Carry Generator & Telescoping Sum",
        "operator_atlas_ids": "addition (`+`), direct sum, mean/total, `Sum`, and translation",
        "primary_scenes": (
            "interaction_constitution:linear_elimination",
            "magnetic:cycle_flux_return",
            "magnetic:grounded_harmonic_offset",
        ),
        "greek_interlocks": "`Theta_total` (`a + b + c`), `Sigma_sum` (`sum_{j in mask} p_j`), `zeta` (`sum_{d|n} phi(d) = n`), `Eta_unit` (`+ 1` carry step)",
        "latin_counterparts": "`LAT-A` (channel admission & additive shift), `LAT-B` (bridge sum $z(1) + z(2)$), `LAT-G` (ground offset $g + v_n$), `LAT-S` (prefix summation & slice index)",
        "bound_carrier": "Pairs $(z_1, z_2) \\in \\{-2..2\\}^2$ in `linear_elimination` ($|K|=25$), triples $(a,b,c) \\in \\{0..3\\}^3$ in `Theta_total` ($|K(op)|=64$), and factor subsets in `Sigma_sum` ($|K(op)|=16$).",
        "bound_quotient": "Additive total $q_+(z_1, z_2) = z_1 + z_2$ (or $N = \\sum_{r=0}^{m-1} \\nu(r)$).",
        "bound_section": "Grounded first-coordinate section $s(S) = (S, 0)$, concentrating the entire sum in the first coordinate.",
        "bound_void": "The relative internal redistribution / antisymmetric difference $z_1 - z_2$ (or the weak-composition simplex $\\mathrm{Comp}_m(N)$ of size $\\binom{N+m-1}{m-1}$).",
        "exaptation_from_whole": (
            "In integer and binary arithmetic, `+` is not a carry-free juxtaposition. Instead, integer addition combines the carry-free bitwise `XOR` surface $x \\oplus y$ with the exact doubled overlap carry $2(x \\mathbin{\\&} y)$:\n"
            "$$x + y = (x \\oplus y) + 2(x \\mathbin{\\&} y), \\qquad \\mathrm{CROSS}(M, 0, M, 0;\\, a, b) = (a \\oplus b) \\oplus (\\mathrm{carry}(a, b) \\ll 1).$$\n"
            "1. **16-Op Prefix-Carry Unification & Evaluation Precedence (`evaluation order`)**: In $\\mathrm{CROSS}(L_p, L_g, L_c, L_n;\\, a, b) = (P \\mathbin{\\&} L_p) \\oplus (G \\mathbin{\\&} L_g) \\oplus ((C \\ll 1) \\mathbin{\\&} L_c) \\oplus L_n$, parallel Kogge–Stone carry $C$ must propagate from $(P, G) = (a \\oplus b,\\, a \\mathbin{\\&} b)$ **first** before applying mask $L_c = M$; gating before carry propagation drops multi-bit ripple carries.\n"
            "2. **Support-Restricted Pair Orientation (`minimal interface`)**: Given $h = u \\mathbin{\\&} v$ and $k = u \\oplus v$ ($h \\mathbin{\\&} k = 0$), recovering the ordered pair $(u, v)$ from $u + v = 2h + k$ requires **only** $\\mathrm{wt}(k)$ orientation bits $s = u \\mathbin{\\&} k \\subseteq k$ ($u = h \\oplus s$, $v = h \\oplus (k \\oplus s)$).\n"
            "3. **Gap-Shift & Completion Conservation**: In discrete complement sections, $V(m, B; x) = x + \\beta(m, B; x)$ shifts index $x$ by omitted gaps below it, while $U(x; J) + E(x; J) = M(x)$ conserves the domain's full resolving span."
        ),
        "exaptation_to_siblings": (
            "What `+` discards when forming a sum $z_1 + z_2$ or $\\sum p_j$ is the internal partition or factor ownership: "
            "in `Sigma_sum` on `(2,3,5,7)`, $2 + 5 = 7$ collides with $7$, separated on the same subset by `*` (`OP-STAR` / `Pi_prod`, where $2 \\times 5 = 10 \\ne 7$), "
            "and in `linear_elimination`, $z_1 + z_2$ stands paired on $(z_1, z_2)$ with the antisymmetric difference $z_1 - z_2$ in `-` (`OP-MINUS`) and `LAT-K`."
        ),
        "selective_null": (
            "On $\\mathbb{Z}^m$, the total-sum covector $C_+ = \\begin{pmatrix} 1 & 1 & \\dots & 1 \\end{pmatrix}$ annihilates the entire $(m-1)$-dimensional zero-sum coboundary subspace $B_\\Delta = \\{v \\in \\mathbb{Z}^m : \\sum v_i = 0\\}$ ($C_+ B_\\Delta = 0$). "
            "In `linear_elimination` ($|K|=25$), Observation 1 ($z_1 + z_2$) has $|H(p)| \\in [1, 5], U \\in [0, 4], M = 24$; "
            "adjoining Observation 2 $(z_1, z_2)$ (or the complementary difference $z_1 - z_2$) closes all 25 states to singletons ($|H(\\Omega)| = 1, U = 0$)."
        ),
        "countercorollary_law": (
            "ASCII `+` (`0x2B` = `43` = `0b0101011`, one bit-flip `42 ^ 1` from the alternating `[7,4,3]` codeword `*`) "
            "has 7-bit bitwise complement `0x7F ^ 0x2B = 0x54` (`84` = `'T'`, transition matrix & additive total, with `43 + 84 = 127` and weight `4 + 3 = 7`). "
            "Under componentwise histogram addition `add_histograms(nu, mu)`, the signed contrast profile satisfies exact linearity: $D(\\nu + \\mu) = D(\\nu) + D(\\mu)$."
        ),
        "are_oeis": "Positive integers $n = \\sum_{k=1}^n 1$, triangular partial sums $T_n = n(n+1)/2$, Pascal binomial recurrence $\\binom{n}{k} = \\binom{n-1}{k-1} + \\binom{n-1}{k}$, and slice coordinate $s = N + m - 1$",
        "not_oeis": "Section addition carry cocycle $\\Gamma(m; u, v) = \\Phi(m; u) + \\Phi(m; v) - \\Phi(m; u+v)$ and carry-free bitwise XOR $x \\oplus y = (x + y) - 2(x \\mathbin{\\&} y)$",
        "bespoke_sections_fn": _make_operator_transport_bespoke("plus"),
        "extra_nonclosure_note": (
            "Over cyclotomic atoms $A(b) = (b-1, b+1, b^2+b+1, b^2-b+1)$, additive subset sums collide in every base ($A_0 + A_1 + A_3 = A_2$), "
            "whereas subset products separate them ($9009 \\ne 111$ at $b = 10$); reconstructing $(u, v)$ from $(u \\mathbin{\\&} v, u \\oplus v)$ needs exactly $\\mathrm{wt}(u \\oplus v)$ orientation bits."
        ),
    },
    {
        "id": "OP-STAR",
        "filename": "OP_04_STAR_MULT_CONVOLVE_DOSSIER.md",
        "symbol_display": "`*`",
        "glyphs": ("*",),
        "name": "Multiplication, Bilinear Leverage, Scale Dilation, Subset Product & Convolution",
        "operator_atlas_ids": "multiplication (`*`), matrix multiplication, tensor/Kronecker product, convolution, and `Product`",
        "primary_scenes": (
            "interaction_constitution:port_dual_transport",
            "interaction_constitution:maxwell_flux_bound",
            "magnetic:mutual_energy_cross_terms",
        ),
        "greek_interlocks": "`Pi_prod` (`prod_{j in mask} p_j`), `rho` (`(b*r) % m` and `(b*r) // m`), `nu_p` ($\\nu_p(a b) = \\nu_p(a) + \\nu_p(b)$)",
        "latin_counterparts": "`LAT-F` & `LAT-P` (port power product $e \\cdot f$), `LAT-M` (coupled mass & matrix product), `LAT-X` (Poynting cross product $E \\times B$)",
        "bound_carrier": "Triples `(effort, flow, scale)` in `port_dual_transport` ($|K|=75$), prime-subset masks in `Pi_prod` ($|K(op)|=16$), and residue triples `(b, m, r)` in `rho` ($|K(op)|=112$).",
        "bound_quotient": "Product value $q_*(e, f, s) = e \\cdot f$ (or subset product $\\prod_{j \\in \\mathrm{mask}} p_j$).",
        "bound_section": "Choose $(P,1,1)$ for $-2\\le P\\le2$ and $(P/2,2,1)$ for $P=\\pm4$. These exhaust the attained powers. The former choice alone exceeds the effort bound at both extremes. A squarefree subset product of distinct primes has its own section by factorization.",
        "bound_void": "The hyperbolic transformer gauge $(e/s, s f)$ (Observation 2 in `port_dual_transport`), the zero-absorber fiber whenever $e=0$ or $f=0$, and the squared overlap factor $P(x \\mathbin{\\&} y)^2$ in $P(x) P(y) = P(x \\oplus y) P(x \\mathbin{\\&} y)^2$.",
        "exaptation_from_whole": (
            "In the finite joint difference law, when both an operator $R$ and a state $z$ vary simultaneously across a transition,\n"
            "$$\\Delta(R z) = R\\,\\Delta z + (\\Delta R)\\,z + (\\Delta R) * (\\Delta z).$$\n"
            "1. **Bilinear Cross-Term & Affine Record Transport (`880 / 1,023` Uncentered Failures)**: Multiplication `*` in $(\\Delta R) * (\\Delta z)$ gives the exact finite bilinear term where linear approximations break down. Across the `1,023` pairs of the first `7` prime-base reptend blocks `(3,2)..(19,21)`, `divmod((b x)(b y), p) = (p q_x q_y + q_x r_y + q_y r_x + (r_x r_y)//p, (r_x r_y)%p)` transports `*` exactly, whereas multiplying affine/scaled records $R(x) = \\alpha x + \\beta$ **before** centering/rescaling (`evaluation order`) fails on all **`880 / 1,023`** nonzero pairs.\n"
            "2. **Mask overlap.** On $A(b) = (b-1, b+1, b^2+b+1, b^2-b+1)$ the product $P(u) P(v) = P(u \\oplus v)\\,P(u \\mathbin{\\&} v)^2$ separates the additive collision $A_0+A_1+A_3=A_2$ at ten (`9009 != 111`). The number of distinguishable products changes at two and three."
        ),
        "exaptation_to_siblings": (
            "In `port_dual_transport` power is invariant under reciprocal scaling $(e/s)(s f) = e f$. Division and multiplication share the scale. "
            "At zero power 27 triples agree. Including both scaled coordinates leaves one, two or three triples, so $U$ is 26, 25 or 24 respectively."
        ),
        "selective_null": (
            "In the real extension the differential of the product vanishes along $(e,-f,s)$ since $fe-ef=0$, "
            "and at $e = 0$ it annihilates $\\delta f$ and $\\delta s$ completely. "
            "In `port_dual_transport` ($|K|=75$), $|H(p)| \\in [6, 27], |H(\\Omega)| \\in [1, 3], U \\in [5, 26], M \\in [72, 74]$."
        ),
        "countercorollary_law": (
            "ASCII `*` (`0x2A` = `42` = `0b0101010`, an exact alternating standard `[7,4,3]` codeword with syndrome `0`) "
            "has 7-bit bitwise complement `0x7F ^ 0x2A = 0x55` (`85` = `'U'` = `0b1010101`, the opposite alternating standard `[7,4,3]` codeword). "
            "Thus `42` (`*`) and `85` (`U`) are the two pure alternating `[7,4,3]` codewords: `0b0101010 ^ 0b1010101 = 0b1111111 = 127`."
        ),
        "are_oeis": "Primorial products $p_n\\# = \\prod_{k=1}^n p_k$, factorials $n! = \\prod_{k=1}^n k$, Cauchy binomial convolutions $\\sum_j \\binom{a}{j}\\binom{b}{n-j} = \\binom{a+b}{n}$, and slice product scalings",
        "not_oeis": "Additive prime-subset sums $\\Sigma_{\\mathrm{sum}}$ (companion of $\\Pi_{\\mathrm{prod}}$) and $p$-adic valuations $\\nu_p(a b) = \\nu_p(a) + \\nu_p(b)$ converting `*` into `+`",
        "bespoke_sections_fn": _bespoke_op_star_zero_absorber,
        "extra_nonclosure_note": (
            "At the double-zero origin `(0, 0, s)` of `port_dual_transport`, zero-absorption `0 * f = 0` and `(0/s, s*0) = (0, 0)` "
            "annihilate the transformer ratio `s in {1, 2, 3}` in both observations, leaving an irreducible 3-state scale gauge nullspace `|H(Omega)| = 3`."
        ),
        "extra_questions": (
            (
                "**Power zero.** Which scales fit scaled coordinates $(0,2)$? How many zero-power inputs become individually identifiable?",
                "Scales 1 and 2 admit flows 2 and 1. Scale 3 would require flow 2/3. Of 27 inputs, 16 stand alone, eight share four records and three have both factors zero.",
            ),
        ),
    },
    {
        "id": "OP-SLASH",
        "scene_rows": {"- **Concrete Picture (": "- **Concrete Picture (the same equation at zero mass):** In `m*x + k*q = u`, the 36 nonzero-mass configurations give one solution each. At zero mass, 4 configurations satisfy `u=k*q` with x unconstrained; 14 do not satisfy it at any x. This is discerned directly from the equation, without dividing by zero."},
        "filename": "OP_05_SLASH_DIV_QUOTIENT_DOSSIER.md",
        "symbol_display": "`/` and `//`",
        "glyphs": ("/",),
        "name": "Exact Ratio, Integer Floor Quotient & Domain-Normalized Completion Ratio",
        "operator_atlas_ids": "rational division (`/`), quotient wrap (`quo`), Euclidean `divmod`, integer floor (`floor`), and quotient map `q`",
        "primary_scenes": (
            "interaction_constitution:action_coefficient_return",
            "interaction_constitution:cosmological_units",
            "interaction_constitution:empty_source_not_zero",
        ),
        "greek_interlocks": "`rho` (`(b*r) // m` retained alongside `(b*r) % m`), `nu_p` (`n // p^v`), `Phi` / `phi` (divisibility `n % k == 0`)",
        "latin_counterparts": "`LAT-Q`, `FOUNDATIONAL-Q` (Euclidean floor quotient), `LAT-R` (remainder companion), `LAT-N` (zero-divisor singularity in `empty_source_not_zero`), `LAT-V`, `FOUNDATIONAL-VINCULUM` (bottom vertex $dv = 0$ uniting radix dot `.` with horizontal fraction bar `/`, `'P' ^ '/' == 0x7F`)",
        "bound_carrier": "Linear action equations $m x + k q = u$ in `action_coefficient_return` ($|K|=54$, where $x = (u - k q)/m$ for $m \\ne 0$ and at $m = 0$ the equality $u=kq$ determines whether every x or none satisfies it), and Euclidean division pairs $(x, m)$.",
        "bound_quotient": "Exact rational quotient $q_/(u - k q, m) = \\frac{u - k q}{m}$ for $m \\ne 0$, integer floor quotient $q_{//}(x, m) = x // m = \\lfloor x / m \\rfloor$, or normalized completion pair $(U(x; J)/M(x), E(x; J)/M(x))$.",
        "bound_section": "Unit-denominator section $s(r) = (r, 1)$ for `/`, or zero-remainder block multiple $s(q) = m q$ for `//`.",
        "bound_void": "For exact `/`: the cancelled scale factor $d = \\gcd(\\text{num}, \\text{den})$ removed by lowest-terms reduction (`(H, hbar, c, omega)` in `cosmological_units`) and the singular zero-denominator fiber at $m = 0$. For floor `//`: the discarded remainder $x \\bmod m = x - m(x // m)$ (`%`).",
        "exaptation_from_whole": (
            "Cross-linked directly with [`MOD/MOD_DOSSIER.md`](dossier://MOD/MOD_DOSSIER.md) and [`Q/Q_DOSSIER.md`](dossier://Q/Q_DOSSIER.md), `/` and `//` separate three distinct operations:\n"
            "1. **Euclidean Quotient vs. Exact Ratio**: Floor division `x // m` strips the non-negative remainder $r = x \\bmod m$ so $x = m(x // m) + r$, whereas rational division `a / b` ($b \\ne 0$) cancels common scale factors $\\gcd(a, b)$.\n"
            "2. **Domain-Normalized Completion Balance**: Dividing unresolved aliases $U(x; J)$ and excluded states $E(x; J)$ by the domain's maximum resolving span $M(x) = |K| - |H(\\Omega; x)|$ turns raw counts into scale-free completion fractions summing to `1`:\n"
            "$$\\frac{U(x; J)}{M(x)} + \\frac{E(x; J)}{M(x)} = 1.$$"
        ),
        "exaptation_to_siblings": (
            "In `action_coefficient_return` ($|K|=54$), dividing $u - k q$ by $m$ succeeds at $m \\in \\{1, 2\\}$, while at the singular boundary $m = 0$ division splits into two distinct topological cases: "
            "`'all-real'` when $u = k q$ (underdetermined degeneracy) and `'empty'` when $u \\ne k q$ (inconsistent obstruction). "
            "Meanwhile, lowest-terms reduction `num / den` hands the cancelled scale factor $\\gcd(\\text{num}, \\text{den})$ directly to Observation 2 (`(H, hbar, c, omega)` in `cosmological_units`)."
        ),
        "selective_null": (
            "Rational division $q_/(a, b) = a / b$ ($b \\ne 0$) annihilates all common projective rescalings $(a, b) \\mapsto (\\lambda a, \\lambda b)$ ($\\lambda \\ne 0$), while floor division $q_{//}(x, m) = \\lfloor x / m \\rfloor$ annihilates the intra-block remainder $r \\in \\{0, \\dots, m-1\\}$. "
            "In `action_coefficient_return` ($|K|=54$), Observation 1 has $|H(p)| \\in [1, 14], |H(\\Omega)| \\in [1, 3], U \\in [0, 12], M \\in [51, 53]$."
        ),
        "countercorollary_law": (
            "ASCII `/` (`0x2F` = `47` = `0b0101111`) has 7-bit bitwise complement `0x7F ^ 0x2F = 0x50` (`80` = `'P'`, primary projector `LAT-P`, `47 + 80 = 127`). "
            "In cold-plasma dispersion, the two polarized quotient modes $\\mathrm{plus} = \\rho/(1+B)$ and $\\mathrm{minus} = \\rho/(1-B)$ reconstruct density and magnetic field via exact rational inversion:\n"
            "$$\\rho = \\frac{2\\,\\mathrm{plus}\\cdot\\mathrm{minus}}{\\mathrm{plus}+\\mathrm{minus}}, \\qquad B = \\frac{\\mathrm{minus}-\\mathrm{plus}}{\\mathrm{plus}+\\mathrm{minus}}.$$"
        ),
        "are_oeis": "Euclidean floor-quotient staircase $\\lfloor n/k \\rfloor$, Dirichlet divisor-quotient sum $\\sum_{k=1}^n \\lfloor n/k \\rfloor = \\sum_{k=1}^n \\tau(k)$, and coprime reduced fractions $(a/\\gcd(a,b),\\, b/\\gcd(a,b))$",
        "not_oeis": "Euclidean remainder $n \\bmod k = n - k\\lfloor n/k \\rfloor$ (discarded by `//`) and common divisor scale $\\gcd(n, k)$ (cancelled by `/`)",
        "bespoke_sections_fn": _bespoke_op_slash_singular_divisor,
        "extra_nonclosure_note": (
            "Across the `54` states of `action_coefficient_return` ($m x + k q = u$), the $18$ zero-mass states have "
            "`4` consistent `'all-real'` pencils ($u = k q$) and `14` inconsistent `'empty'` obstructions ($u \\ne k q$), where `(0, k, q)` leaves up to `|H(Omega)| = 3` inconsistent $u$-values unpinned."
        ),
        "extra_questions": (
            (
                "**The action relation at zero mass**: How do the `54` states of `action_coefficient_return` ($m x + k q = u$) partition across regular rational division vs. the singular divisor $m = 0$?",
                "`36` states have $m \\in \\{1, 2\\}$ and yield unique rational quotients `(u - k*q)/m` (`|H(Omega)| = 1`); the `18` singular states at $m = 0$ split into `4` consistent `'all-real'` lines ($u = k q$, the equality `0*x=0`) and `14` inconsistent `'empty'` fibers ($u \\ne k q$, inconsistent equality `0*x=c` with `|H(Omega)| in [2, 3]`).",
            ),
        ),
    },
    {
        "id": "OP-AMPERSAND",
        "filename": "OP_06_AMPERSAND_BIT_AND_OVERLAP_DOSSIER.md",
        "symbol_display": "`&`",
        "glyphs": ("&",),
        "name": "Bitwise AND, Overlap Carry Generator, Set Intersection & Joint Witness",
        "operator_atlas_ids": "bitwise AND (`&`), set intersection, overlap weight `Gamma_overlap`, and Hamming weight `wt`",
        "primary_scenes": (
            "interaction_constitution:admission_joint_parameters",
            "interaction_constitution:join_projection_order",
            "interaction_constitution:alphabet_encoding_return",
        ),
        "greek_interlocks": "`Iota_incidence` (`wt(left & right)` with `wt(left | right)`), `Gamma_overlap` (`wt(left) + wt(right) - wt(left ^ right) = 2 * wt(left & right)`), `Pi_prod` (`P(left & right)^2`)",
        "latin_counterparts": "`LAT-I` (fiber intersection & instance resolution), `LAT-G` (carry overlap $\\Gamma_{\\mathrm{overlap}}$), `LAT-K` (coupling kernel), `PRES-15-RELATION-AND-COINCIDENCE-WITH-AND` (joint witness coincidence)",
        "bound_carrier": "256 bitset pairs `(left, right)` $\\in \\{0..15\\}^2$ in `Iota_incidence` and `Gamma_overlap`, and joint horizon intersections $H(x; J) = \\bigcap_{a \\in J} H(x; a)$.",
        "bound_quotient": "Bitwise intersection $q_{\\&}(x, y) = x \\mathbin{\\&} y$ (or overlap weight $\\mathrm{wt}(x \\mathbin{\\&} y)$ in `Iota_incidence` and $2\\,\\mathrm{wt}(x \\mathbin{\\&} y)$ in `Gamma_overlap`).",
        "bound_section": "Diagonal idempotent section $s(z) = (z, z)$ (since $z \\mathbin{\\&} z = z$).",
        "bound_void": "The symmetric difference / non-overlapping bits $x \\oplus y = (x \\mid y) - (x \\mathbin{\\&} y)$ (`OP-CARET`) and the asymmetric ownership split $(x \\setminus y, y \\setminus x)$ identifying which operand supplied each singly occupied bit.",
        "exaptation_from_whole": (
            "`&` is the **exact carry-and-overlap operator** bridging linear `XOR` (`^`) to integer addition (`+`) and multiplication (`*`):\n"
            "$$x + y = (x \\oplus y) + 2(x \\mathbin{\\&} y), \\qquad \\mathrm{wt}(x) + \\mathrm{wt}(y) - \\mathrm{wt}(x \\oplus y) = 2\\,\\mathrm{wt}(x \\mathbin{\\&} y) = \\Gamma_{\\mathrm{overlap}}(x, y),$$\n"
            "$$P(x) P(y) = P(x \\oplus y)\\,P(x \\mathbin{\\&} y)^2.$$\n"
            "Whatever `XOR` drops when two `1`-bits collide ($1 \\oplus 1 = 0$) is preserved without loss by `x & y` (verified across all `7,680` cyclotomic bitmask pairs for $b = 2..31$, and serving as the generate mask $G = a \\mathbin{\\&} b$ in $\\mathrm{CROSS}(L_p, L_g, L_c, L_n)$). "
            "**Support-Restricted Pair Orientation (evaluation-order and minimal-interface)**: Partition seats into shared meet $h = u \\mathbin{\\&} v$ and symmetric difference $k = u \\oplus v$ ($h \\mathbin{\\&} k = 0$) **first**; recovering the ordered pair $(u, v)$ then requires **only** $\\mathrm{wt}(k)$ orientation bits $s = u \\mathbin{\\&} k \\subseteq k$ ($u = h \\oplus s,\\; v = h \\oplus (k \\oplus s)$). Across every verification domain $K$, `&` also performs **joint horizon intersection** $H(x; \\{0, 1\\}) = H(x; \\{0\\}) \\cap H(x; \\{1\\})$."
        ),
        "exaptation_to_siblings": (
            "Because $x \\mathbin{\\&} y$ retains only doubly occupied bit positions ($1 \\mathbin{\\&} 1 = 1$) and zeros out singly occupied positions ($1 \\mathbin{\\&} 0 = 0 \\mathbin{\\&} 1 = 0$), "
            "its discarded singly occupied shell is the exact `XOR` mask $x \\oplus y$ (`OP-CARET`), while its union companion $\\mathrm{wt}(x \\mid y) = \\mathrm{wt}(x \\mathbin{\\&} y) + \\mathrm{wt}(x \\oplus y)$ forms Observation 2 in `Iota_incidence`."
        ),
        "selective_null": (
            "For any fixed mask $m$, the filter $C_m(x) = x \\mathbin{\\&} m$ on $\\mathbb{F}_2^w$ is an **idempotent projector** ($C_m^2 = C_m$) annihilating every bit seat where $m_i = 0$, i.e. $B_m = \\{z : z \\mathbin{\\&} m = 0\\}$ ($C_m B_m = 0$). "
            "In `Iota_incidence` ($|K(op)|=256$), Observation 1 $\\mathrm{wt}(x \\mathbin{\\&} y)$ has $|H(p)| \\in [1, 81], |H(\\Omega)| \\in [1, 32], U \\in [0, 80], M \\in [224, 255]$."
        ),
        "countercorollary_law": (
            "ASCII `&` (`0x26` = `38` = `0b0100110`) has 7-bit bitwise complement `0x7F ^ 0x26 = 0x59` (`89` = `'Y'`, Yield, `38 + 89 = 127`). "
            "For signed binary indicators $\\chi_1, \\chi_2 \\in \\{-1, +1\\}$, the intersection indicator $H_1 \\cap H_2$ (`&`) obeys the exact quadratic identity:\n"
            "$$\\chi_{H_1 \\cap H_2} = \\frac{\\chi_1 \\chi_2 + \\chi_1 + \\chi_2 - 1}{2}.$$"
        ),
        "are_oeis": "Bitwise AND overlap table $n \\mathbin{\\&} k$, binary Hamming weight $\\mathrm{wt}(x) = \\mathrm{popcount}(x)$, and Kummer carry count driven by $2(x \\mathbin{\\&} y)$",
        "not_oeis": "Bitwise XOR symmetric difference $n \\oplus k = (n + k) - 2(n \\mathbin{\\&} k)$ and bitwise OR union $n \\mid k = (n \\oplus k) + (n \\mathbin{\\&} k)$",
        "bespoke_sections_fn": _make_free_vs_coupled_operator_bespoke("ampersand"),
        "extra_nonclosure_note": (
            "On `admission_joint_parameters` ($2 \\times 2 = 4$), `&` intersects independent channels with `|N(R)| = 0` (`(1, 1, 1, 1)` contingency, `xor_gap = 0`), "
            "whereas on `join_projection_order` (`|N(R)| = 4`) and `alphabet_encoding_return` (`|N(R)| = 7722`), cross-channel coupling causes forbidden marginal intersections $H_a \\cap H_b = \\varnothing$."
        ),
        "extra_questions": (
            (
                "**Free Product (`|N(R)| = 0`) vs. Coupled Intersection (`|N(R)| > 0`)**: Why does fiber intersection $H_a \\cap H_b$ (`&`) succeed on every marginal pair $(a, b)$ in `admission_joint_parameters` while leaving `4` empty intersections in `join_projection_order`?",
                "`admission_joint_parameters` is the unique Archetype II free Cartesian product ($A(R) = I_1 \\times I_2 = 2 \\times 2 = 4,\\; \\lvert N(R)\\rvert = 0$), so all four contingency cells equal `(1, 1, 1, 1)`. In `join_projection_order` ($\\lvert K\\rvert = 5$ inside $3 \\times 3 = 9$), `|N(R)| = 4` marginal pairs never co-occur on any shared source state $k$, giving $H_a \\cap H_b = \\varnothing$.",
            ),
        ),
    },
    {
        "id": "OP-CARET",
        "filename": "OP_07_CARET_BIT_XOR_SURFACE_DOSSIER.md",
        "symbol_display": "`^` ($\\oplus$)",
        "glyphs": ("^",),
        "name": "Bitwise XOR, Relative Difference Mask, Hamming Decoding & Bitwise Inversion",
        "operator_atlas_ids": "bitwise XOR (`^`), exponentiation (`^`), XNOR, syndrome decoding, Hamming chart, and Walsh-Hadamard transform",
        "primary_scenes": (
            "interaction_constitution:alphabet_encoding_return",
            "interaction_constitution:admission_joint_parameters",
            "interaction_constitution:maxwell_flux_bound",
        ),
        "greek_interlocks": "`epsilon` & `kappa` (`word = codeword ^ leader`), `sigma` (`((1<<w)-1) ^ x`), `Eta_unit` (`(((1<<w)-1) ^ x) + 1`), `Gamma_overlap` (`wt(x)+wt(y)-wt(x^y)`)",
        "latin_counterparts": "`LAT-X` (bitwise XOR & symmetric difference), `LAT-E` (syndrome coset leader $\\epsilon$), `LAT-K` (codeword center $\\kappa$), `LAT-H` (parity-check matrix $H$)",
        "bound_carrier": "The 128 seven-bit words $w \\in \\{0..127\\}$ in `epsilon` and `kappa`, the 256 three-input Boolean truth tables (`255 ^ mask`), and the 117 glyphs in `alphabet_encoding_return` (`lower ^ upper`).",
        "bound_quotient": "Relative XOR mask $q_\\oplus(w, p) = w \\oplus p$, syndrome-decoded codeword $\\kappa(w) = w \\oplus \\epsilon(w)$, or bitwise complement $\\sigma_w(x) = (2^w - 1) \\oplus x$.",
        "bound_section": "Origin-pinned section $s(d) = (d, 0)$ (since $d \\oplus 0 = d$), or `[7,4,3]` kernel section $\\ker(H) \\hookrightarrow \\mathbb{F}_2^7$.",
        "bound_void": "The omitted bitwise carry overlap $2(x \\mathbin{\\&} y) = (x + y) - (x \\oplus y)$ (`OP-AMPERSAND`), the reference pin $p$ in $w \\oplus p$, and the cubic Fano associator defect $\\epsilon(s_1) \\oplus \\epsilon(s_2) \\oplus \\epsilon(s_1 \\oplus s_2) \\in \\ker(H)$.",
        "exaptation_from_whole": (
            "`^` (`XOR`) implements carry-free $\\mathbb{F}_2$ addition, Hamming error decoding, and full-width bit inversion across three core roles:\n"
            "1. **Pin-Relative Difference Surface**: `whole ^ pin` cancels every bit shared by `whole` and `pin` ($1 \\oplus 1 = 0$) and isolates exclusively the symmetric-difference bits where they differ.\n"
            "2. **Minimum-Weight Hamming Split & Schreier Projective-Line Zipper**: Every 7-bit word decomposes uniquely as `word = codeword ^ leader` ($w = \\kappa(w) \\oplus \\epsilon(w)$), and across multi-hop Hamming trajectories $[2^r-1, 2^r-1-r, 3]$, accumulating running syndrome $S_{i-1}$ **first** (`evaluation order`) zips nonlinear coset leaders via $\\kappa_r(s, t) = \\ell_r(s) \\oplus \\ell_r(t) \\oplus \\ell_r(s \\oplus t) \\in \\ker H_r$ (`4,680 / 4,680` associator triples across $r = 1..4$). In $\\mathrm{CROSS}(L_p, L_g, L_c, L_n)$, `^` defines the propagate mask $P = a \\oplus b$ and support $k = u \\oplus v$ (`wt(k)` orientation bits `s = u & k` for `minimal interface` pair recovery).\n"
            "3. **Full-Register Bitwise Inversion**: XORing with the all-ones mask `0x7F` (`127`, or `255` on 8-bit truth tables, or $2^w - 1$ in `sigma`) produces the exact 7-bit complement `0x7F ^ w`."
        ),
        "exaptation_to_siblings": (
            "What `^` discards—the carry overlap $2(x \\mathbin{\\&} y)$—feeds `&` (`OP-AMPERSAND`) and `Gamma_overlap`. "
            "Crucially, **arbitrary disagreement-signature sets are not closed under `^`** (for instance `(0,0), (1,0), (0,1)` yields a non-attained XOR combination), "
            "and because single-bit minimum-weight syndrome leaders $\\epsilon$ are nonlinear under `^`, their coboundary $\\epsilon(s_1) \\oplus \\epsilon(s_2) \\oplus \\epsilon(s_1 \\oplus s_2)$ generates a **weight-3 Fano line codeword** in $\\ker(H)$."
        ),
        "selective_null": (
            "For any pair $(x, y) \\in (\\mathbb{F}_2^w)^2$, $C_\\oplus(x, y) = x \\oplus y$ annihilates all common bitwise translations $(x, y) \\mapsto (x \\oplus c, y \\oplus c)$ ($c \\oplus c = 0$). "
            "In `epsilon` ($|K(op)|=128$), $\\epsilon(w) = w \\oplus \\kappa(w)$ collapses the 16-word codeword kernel $\\ker(H)$ ($|H(p)| = 16, U = 15, M = 127$); "
            "in `kappa` ($|K(op)|=128$), $\\kappa(w) = w \\oplus \\epsilon(w)$ collapses each 8-word syndrome sphere ($|H(p)| = 8, U = 7, M = 127$). Jointly $(\\kappa(w), \\epsilon(w))$ gives $U = 0$ and $|H(\\Omega)| = 1$."
        ),
        "countercorollary_law": (
            "ASCII `^` (`0x5E` = `94` = `0b1011110`) has 7-bit bitwise complement `0x7F ^ 0x5E = 0x21` (`33` = `'!'`, the negation/complement operator). "
            "Thus `'^'` (`0x5E`) and `'!'` (`0x21`) form a literal 7-bit complementary pair: `94 ^ 33 = 127`, `94 + 33 = 127`, and `popcount(94) + popcount(33) = 5 + 2 = 7`."
        ),
        "are_oeis": "Bitwise XOR triangle $n \\oplus k$, `[7,4,3]` / `[8,4,4]` Hamming weight enumerators ($1 + 7z^3 + 7z^4 + z^7$ and $1 + 14z^4 + z^8$), and width-$w$ ones'-complement $(2^w - 1) \\oplus x$",
        "not_oeis": "Bitwise AND carry overlap $n \\mathbin{\\&} k$ (omitted by XOR) and ordinary integer sum $(x \\oplus y) + 2(x \\mathbin{\\&} y)$",
        "bespoke_sections_fn": _make_operator_transport_bespoke("caret"),
    },
    {
        "id": "OP-PERCENT",
        "filename": "OP_08_PERCENT_MOD_RESIDUE_DOSSIER.md",
        "symbol_display": "`%` (`mod`)",
        "glyphs": ("%",),
        "name": "Modulo Operator, Cyclic Remainder Projection, Parity Check & Scale/Format-Channel Prefix",
        "operator_atlas_ids": "modulo congruence (`mod`), remainder (`rem`), Euclidean `divmod`, and multiplicative order `ord`",
        "primary_scenes": (
            "interaction_constitution:alphabet_encoding_return",
            "interaction_constitution:finite_return",
            "interaction_constitution:action_coefficient_return",
        ),
        "greek_interlocks": "`rho` (`(b * r) % m` with `(b * r) // m`), `Phi` & `phi` (`length % k == 0`), `chi` (`1 if x % 2 == 0 else -1`), `Eta_unit` (`(-x) % (1 << width)`)",
        "latin_counterparts": "`MOD`, `LAT-R` (Euclidean remainder & section return), `LAT-M` (modulus $m$), `LAT-Q` (`//` floor-quotient companion)",
        "bound_carrier": "The 112 modular multiplication triples `(b, m, r)` in `rho`, the 72 divisibility pairs `(length, k)` in `phi`, and the 117 glyph codepoints (`codepoint % 2` and `codepoint % 128`).",
        "bound_quotient": "Canonical remainder $q_\\%(x, m) = x \\bmod m = x - m\\lfloor x / m \\rfloor \\in \\{0, \\dots, m-1\\}$.",
        "bound_section": "Least-nonnegative representative section $s(r) = r \\in \\{0, \\dots, m-1\\}$.",
        "bound_void": "The discarded integer winding multiple $m\\lfloor x / m \\rfloor$, whose block count $\\lfloor x / m \\rfloor$ is tracked separately by `Q` / `//` (Observation 2 in `rho`).",
        "exaptation_from_whole": (
            "Cross-linked directly with [`MOD/MOD_DOSSIER.md`](dossier://MOD/MOD_DOSSIER.md), `%` serves two complementary roles:\n"
            "1. **Arithmetic Bound & Winding Split (`rho`, `phi`, `chi`, `Eta_unit`)**: `(b * r) % m` (Observation 1 in `rho`) discards the winding quotient `(b * r) // m` (Observation 2) so that $b r = m((b r) // m) + ((b r) \\bmod m)$. When $x = k m$, `x % m == 0` certifies exact divisibility without erasing the quotient block count $k = x // m$.\n"
            "2. **Normalized Percentage Ratio & Format-Channel Specifier (`x% = x / 100`, `%d / %x / %s`)**: In quantitative exposition and typed formatting, `%` either normalizes a dimensionless ratio per hundred ($x\\% = x/100$) or introduces a typed format/metadata channel tag without conflating channel syntax with the underlying integer residue."
        ),
        "exaptation_to_siblings": (
            "What `%` drops—the floor quotient $\\lfloor (b r) / m \\rfloor$—is the primary coordinate of [`Q/Q_DOSSIER.md`](dossier://Q/Q_DOSSIER.md) and `OP-SLASH` (`//`), "
            "while its divisibility test `(x % k == 0)` constructs the divisor lattice `divisors(n)` used by `GR-zeta`, `GR-mu`, `GR-tau`, `GR-phi`, and `GR-omega`."
        ),
        "selective_null": (
            "At fixed modulus $m$, $C_\\%(x) = x \\bmod m$ annihilates the entire period lattice $m\\mathbb{Z}$ ($C_\\%(x + k m) = C_\\%(x)$). "
            "In `rho` ($|K(op)|=112$), Observation 1 `(b * r) % m` has $|H(p)| \\in [6, 26], |H(f)| \\in [1, 62], |H(\\Omega)| \\in [1, 21], U \\in [2, 24], M \\in [91, 111]$."
        ),
        "countercorollary_law": (
            "ASCII `%` (`0x25` = `37` = `0b0100101`) has 7-bit bitwise complement `0x7F ^ 0x25 = 0x5A` (`90` = `'Z'`, cyclic zero closure `LAT-Z` / `GR-zeta`). "
            "Thus `%` (`37`, modular cycle residue) and `'Z'` (`90`, cyclic zero closure) satisfy `37 + 90 = 127` (`0x7F`) with `popcount(37) + popcount(90) = 3 + 4 = 7`."
        ),
        "are_oeis": "Euclidean remainder triangle $n \\bmod k = n - k\\lfloor n/k \\rfloor$, binary parity sequence $n \\bmod 2 \\in \\{0, 1\\}$, and fixed-modulus periodic remainder sequences $n \\bmod m$",
        "not_oeis": "Euclidean floor quotient $\\lfloor n/k \\rfloor$ (dropped by `%`) and reflected complement remainder $(k - 1) - (n \\bmod k)$",
    },
    {
        "id": "OP-BANG",
        "filename": "OP_09_BANG_NOT_COMPLEMENT_DOSSIER.md",
        "symbol_display": "`!` ($K \\setminus H$, `!=`, $n!$, $!n$)",
        "glyphs": ("!",),
        "name": "Carrier-Relative Complement, Inequality, Factorial & Derangement Subfactorial",
        "operator_atlas_ids": "logical complement, inequality (`!=`), joint exclusion, set complement, and binomial/factorial",
        "primary_scenes": (
            "interaction_constitution:empty_source_not_zero",
            "interaction_constitution:holonomy_not_emission",
            "magnetic:sensor_law_not_storage_law",
        ),
        "greek_interlocks": "`sigma` (`(2^w - 1) ^ x`), `Eta_unit` (`(~x + 1) mod 2^w`), `chi` (signed contrast $D = |H| - |K \\setminus H|$)",
        "latin_counterparts": "`LAT-N` (logical complement & null-domain separation), `LAT-E` ($e^{-1} = \\lim !n / n!$), `LAT-Z` (`holonomy_not_emission`)",
        "bound_carrier": "Every finite domain $K$ under carrier-relative exclusion $K \\setminus H(x; J)$, together with the 256 three-input Boolean truth tables.",
        "bound_quotient": "Domain-relative excluded set $K \\setminus H(x; J) = \\{y \\in K : q(J; y) \\ne q(J; x)\\}$, of size $E(x; J) = |K| - |H(x; J)|$.",
        "bound_section": "Double-complement involution on a fixed carrier $K$: $K \\setminus (K \\setminus H(x; J)) = H(x; J)$ (involutive **only** while the ambient domain $K$ stays fixed).",
        "bound_void": "The unresolved alias excess $U(x; J) = |H(x; J)| - |H(\\Omega; x)| = M(x) - E(x; J)$, together with the strict four-way separation of excluded states, unresolved aliases, valid numeric zero, and empty/out-of-domain fibers in `empty_source_not_zero`.",
        "exaptation_from_whole": (
            "`!` defines operational discrimination by specifying exactly which states in a declared domain $K$ an observation rules out:\n"
            "1. **Normalized Exclusion Fraction**: At state $x \\in K$, the discriminating power of observation family $J$ comes from the states it excludes, $E(x; J) = |K \\setminus H(x; J)|$, normalized by the domain's maximum resolving span $M(x) = |K| - |H(\\Omega; x)|$ (`E(x; J) / M(x)`).\n"
            "2. **Separating Distinct Failure & Zero Modes**: In `empty_source_not_zero` and `holonomy_not_emission`, four distinct phenomena are kept strictly separate:\n"
            "   - **Excluded states**: $y \\in K \\setminus H(x; J)$ with count $E(x; J)$;\n"
            "   - **Unresolved aliases**: $y \\in H(x; J) \\setminus H(\\Omega; x)$ agreeing on Observation 1 yet separated by Observation 2, with count $U(x; J) = M(x) - E(x; J)$;\n"
            "   - **Balanced zero**: valid numeric zero `(0)` or vanishing loop integral $\\oint E \\cdot dl = 0$ with non-zero interior flux $E \\times B \\ne 0$;\n"
            "   - **Empty / out-of-domain fiber**: empty real solution set `()`, undefined `1/0`, or forgotten kernel residual $x - s(q(x))$.\n"
            "3. **Combinatorial Derangements ($n!$ and $!n$)**: Out of $n!$ permutations, forbidding every fixed point $\\sigma(i) = i$ isolates the subfactorial derangements $!n = n! \\sum_{k=0}^n (-1)^k / k!$, yielding $n! = \\sum_{k=0}^n \\binom{n}{k} !(n-k)$."
        ),
        "exaptation_to_siblings": (
            "Because $E(x; J) = |K \\setminus H(x; J)|$ and $U(x; J) = |H(x; J) \\setminus H(\\Omega; x)|$ satisfy $U(x; J) + E(x; J) = M(x)$, "
            "every additional state excluded by adjoining a new observation ($\\Delta E > 0$) produces an equal and opposite reduction in alias ambiguity ($\\Delta U = -\\Delta E$)."
        ),
        "selective_null": (
            "The coarse inequality check $q_!(y; x) = [q_a(y) \\ne q_a(x)]$ merges all mutually distinct excluded elements $y, y' \\in K \\setminus H(x; a)$ into a single `False` bucket until complementary details are retained. "
            "In `empty_source_not_zero` ($|K|=5$), Observation 1 merges 3 distinct failure/inadmissible states into `False` ($|H_{\\mathrm{False}}| = 3, U = 2, M = 4$); Observation 2 retains the exact typed cause (`'undefined'`, `'outside-domain'`, `('solutions', ())`) and closes all 5 states to singletons ($|H(\\Omega)| = 1, U = 0$)."
        ),
        "countercorollary_law": (
            "ASCII `!` (`0x21` = `33` = `0b0100001`) and ASCII `^` (`0x5E` = `94` = `0b1011110`) satisfy **`'!' ^ '^' == 0x7F` (`33 + 94 = 127`)**. "
            "On every finite domain $K$, the indicator of compatible states $\\mathbf{1}_{H(x; a)}$ and the indicator of excluded states $\\mathbf{1}_{K \\setminus H(x; a)}$ are exact bitwise complements: "
            "$\\mathbf{1}_{H(x; a)}(y) \\oplus \\mathbf{1}_{K \\setminus H(x; a)}(y) = 1$, with signed balance $D = |H(x; a)| - |K \\setminus H(x; a)| = 2|H(x; a)| - |K|$."
        ),
        "are_oeis": "Subfactorial derangements $!n = n!\\sum_{k=0}^n (-1)^k/k!$ (zero fixed points), factorials $n!$, and non-divisor count $n - \\tau(n)$",
        "not_oeis": "Rencontres numbers $\\binom{n}{k}!(n-k)$ (permutations with $k$ fixed points, summing to $n!$) and binary subset count $2^n$",
    },
    {
        "id": "OP-QUESTION",
        "filename": "OP_10_QUESTION_INTERROGATIVE_PROBE_DOSSIER.md",
        "symbol_display": "`?`",
        "glyphs": ("?",),
        "name": "Interrogative Probe, Attained-Value Incidence Matrix & Conditional Selector",
        "operator_atlas_ids": "equality query (`=`), equivalence fiber, kernel pair `Eq`, and syndrome switch",
        "primary_scenes": (
            "interaction_constitution:alphabet_encoding_return",
            "interaction_constitution:empty_source_not_zero",
            "interaction_constitution:regular_lift_counterexample",
        ),
        "greek_interlocks": "`phi` (conditional gate `totient(k) if length % k == 0 else 0`), `epsilon` / `kappa` (7-bit Hamming parity probe), `chi` (`1 if x % 2 == 0 else -1`)",
        "latin_counterparts": "`LAT-Q` (attained-value query channel), `LAT-W` (interrogative probe coordinates), `LAT-H` (compatible horizon $H(x; J)$)",
        "bound_carrier": "Any observation relation table under attained-value equality probes and simultaneous multi-coordinate determination.",
        "bound_quotient": "The tuple of boolean equality probes $q_?(x) = \\bigl(q_{\\text{pos}}(x) = v\\bigr)_{v \\in \\mathrm{Labels}}$, or the conditional selector `c ? a : b` (`a if c else b`).",
        "bound_section": "Unique one-hot attained label lookup $s(e_v) = v$, or pinned query dictionary `supplied = {j: value}`.",
        "bound_void": "Unqueried observation positions `positions \\ selected` and the surviving compatible fiber `within` whenever `len(within) > 1` (`determined[j] == False`).",
        "exaptation_from_whole": (
            "In relational verification, a query `?` is **the exact incidence matrix of attained values** `(reading_key(obs[pos]) == reading_key(label) for label in labels)` generated directly by the domain's own realizations. "
            "When only a subset `selected` of queries is supplied, the surviving horizon consists of all states whose disagreement signatures fail to intersect `selected`."
        ),
        "exaptation_to_siblings": (
            "Evaluating query values in `simultaneous_determination` partitions the domain into `within` (compatible states) and `without` (excluded complement $K \\setminus H$ in `!`), "
            "returning `determined = tuple(bool(within) and len(v) == 1 for v in possible)` to certify which target coordinates become uniquely determined without a separate solver."
        ),
        "selective_null": (
            "Querying only a proper subset $S \\subset \\mathrm{Labels}$ merges all states taking values outside $S$: "
            "if neither $x$ nor $y$ assumes a label in $S$, then $q_{?, S}(x) = (0, \\dots, 0) = q_{?, S}(y)$, keeping $x$ and $y$ indistinguishable in the `'none-of-the-selected'` bucket until their label in $\\mathrm{Labels} \\setminus S$ is queried."
        ),
        "countercorollary_law": (
            "ASCII `?` (`0x3F` = `63` = `0b0111111`, the exact 6-bit all-ones Mersenne mask $2^6 - 1 = 63$) "
            "has 7-bit bitwise complement `0x7F ^ 0x3F = 0x40` (`64` = `'@'`, the 7th-bit apex pin `0b1000000` = $2^6$). "
            "Thus `'?'` (`0b0111111`) and `'@'` (`0b1000000`) partition all 7 bits of `0x7F` (`63 + 64 = 127`) with zero overlap (`63 & 64 = 0`)."
        ),
        "are_oeis": "Binary query subset powers $2^n$, Gaussian binomial subspace counts $\\sum_{k=0}^n \\binom{n}{k}_2$ over $\\mathbb{F}_2$, and combinadic slice index $s = N + m - 1$",
        "not_oeis": "Non-empty Mersenne bitmask counts $2^n - 1$ (where $2^6 - 1 = 63 = \\mathrm{ord}('?')$)",
    },
    {
        "id": "OP-COMMA",
        "filename": "OP_11_COMMA_TUPLE_JOIN_DOSSIER.md",
        "symbol_display": "`,`",
        "glyphs": (",",),
        "name": "Tuple Join, Joint Observation Pairing & {3, 6, 9} Layer-Break Separators",
        "operator_atlas_ids": "direct sum / product tuple, set intersection of observations, `divmod` pair `(q, r)`, and `{3, 6, 9}` comma separators",
        "primary_scenes": (
            "interaction_constitution:admission_joint_parameters",
            "interaction_constitution:join_projection_order",
            "magnetic:section_independent_calibration",
        ),
        "greek_interlocks": "All 21 typed Greek operations (each row joins `(source, Obs 1, Obs 2)` with `,`), `Delta` (`(b-a, c-b, a-c)`), `psi` (`divmod(2x+b, 2) = (x, b)`)",
        "latin_counterparts": "`LAT-I` & `LAT-J` (Joint admission and join-projection order), `LAT-A` & `LAT-B` (Paired channels `(a, b)`), `CONCEPT-EQUIPOISE` (`{3, 6, 9}` layer cuts)",
        "bound_carrier": (
            "Every joint observation table `(source, Obs 1, Obs 2)`, together with the 10-slot `[10,6,4]` $\\leftrightarrow$ `[8,4,4]` $\\leftrightarrow$ `[7,4,3]` equilibrium carrier "
            "where the three omitted positions `{3, 6, 9}` act as layer-break comma separators dividing `[0, 1, 2]`, `[4, 5]`, `[7, 8]`."
        ),
        "bound_quotient": "Joint product observation $q_{(a, b)}(x) = (q_a(x), q_b(x))$, whose fiber is the exact intersection $H(x; (a, b)) = H(x; (a)) \\cap H(x; (b))$.",
        "bound_section": "Diagonal embedding $s(v) = (v, v)$ or projection recovery from `(Obs 1, Obs 2)`.",
        "bound_void": (
            "The cross-term compatibility constraint $\\mathcal{R} \\subsetneq A \\times B$: separate marginal attainability of `a` and `b` does **not** imply the joint tuple `(a, b)` is attained "
            "($|N(R)| = |(I_1 \\times I_2) \\setminus A(R)|$ impossible joint pairs), together with the three omitted gap slots $C = \\{3, 6, 9\\}$ separating the 7 attained slots $V = \\{0, 1, 2, 4, 5, 7, 8\\}$."
        ),
        "exaptation_from_whole": (
            "Comma juxtaposition `,` acts as the structural glue across both joint observations and segmented code towers:\n"
            "1. **Joint Observation Intersection**: Because a single scalar projection $q_a$ routinely leaves unresolved aliases ($U(x; a) > 0$), pairing two incomplete observations into an ordered tuple `(q_0(x), q_1(x))` intersects their equivalence fibers ($\\mathrm{Eq}(q_0, q_1) = \\mathrm{Eq}(q_0) \\cap \\mathrm{Eq}(q_1)$), collapsing $U$ to zero without introducing new arithmetic.\n"
            "2. **Three `{3, 6, 9}` Layer-Break Separators**: On the 10-slot `[10,6,4]` carrier `0..9`, the 7 attained `[7,4,3]` positions $V = \\{0, 1, 2, 4, 5, 7, 8\\}$ are separated by the three omitted positions `3, 6, 9` at normalized wall cuts `1/3, 2/3, 1`, paired with the 6-digit period-6 cyclic orbit `142857`.\n"
            "3. **Minimal Ordered-Pair Interface (evaluation-order and minimal-interface)**: Intersect observations on shared source occurrences **first** before forming Cartesian pairs `(a, b)` (projecting separately first fabricates `|N(R)|` phantom tuples); for binary word pairs $(u, v)$, given symmetric invariants $(h, k) = (u \\mathbin{\\&} v,\\, u \\oplus v)$, comma-ordered slot orientation requires **only** $\\mathrm{wt}(k)$ bits $s = u \\mathbin{\\&} k$ (`u = h ^ s`, `v = h ^ (k ^ s)`)."
        ),
        "exaptation_to_siblings": (
            "Across the verification domains, `,` separates consecutive terms of the signed cut-balance sequence `0, 1, 0, 0, 2, 1, 1, -1, ...`, "
            "joins `(nu, h) = decode(j)`, carries signed character pairs `(left_sign, right_sign)`, "
            "and pairs with bracket delimiters (`OP-PAREN`) to mark the `{3, 6, 9}` transitions between structural strata."
        ),
        "selective_null": (
            "Projecting a comma-joined pair `(a, b)` onto its first slot `a` applies $C_0 = \\begin{pmatrix} I & 0 \\end{pmatrix}$ (annihilating `b`), while projecting onto `b` applies $C_1 = \\begin{pmatrix} 0 & I \\end{pmatrix}$ (annihilating `a`). "
            "Retaining the joined pair `(a, b)` stacks both rows into $C_{(0,1)} = \\begin{pmatrix} C_0 \\\\ C_1 \\end{pmatrix}$, whose kernel is $\\ker(C_0) \\cap \\ker(C_1) = 0$ on `admission_joint_parameters` ($|K|=4$), `join_projection_order` ($|K|=5$), and `finite_return` ($|K|=5$)."
        ),
        "countercorollary_law": (
            "ASCII `,` (`0x2C` = `44` = `0b0101100`, an even-weight word one bit-flip from codeword `45`) "
            "has 7-bit bitwise complement `0x7F ^ 0x2C = 0x53` (`83` = `'S'`, canonical section & slice carrier `LAT-S`). "
            "Thus `,` (`44`, tuple join within a domain) and `'S'` (`83`, the domain/slice carrier itself) sum to `44 + 83 = 127` (`0x7F`) with bit weight `3 + 4 = 7`."
        ),
        "are_oeis": "Comma-separated alternating signed integers $0, 1, -1, 2, -2, \\dots$ and tetrahedral combinadic coordinates $(s, k, h)$ (`s = N + m - 1, k = m - 1, 1 <= h <= m`)",
        "not_oeis": "Weak-composition divider-bar counts $\\binom{N+m-1}{m-1}$ across $(m-1)$ comma-separated bar slots",
        "bespoke_sections_fn": _make_free_vs_coupled_operator_bespoke("comma"),
        "extra_nonclosure_note": (
            "Ordered tuple pairing `(a, b)` via `,` spans the full Cartesian square $I_1 \\times I_2 = 2 \\times 2 = 4$ (`|N(R)| = 0`) on `admission_joint_parameters`, "
            "yet on coupled domains (`join_projection_order` `|N(R)| = 4`, `section_independent_calibration` `|N(R)| = 480`) separate marginal projections cannot be re-paired freely without creating phantom tuples."
        ),
        "extra_questions": (
            (
                "**Ordered Tuple Pairing vs. Marginal Product (`|N(R)| = 0` vs. `|N(R)| > 0`)**: How does comma pairing `(a, b)` on `admission_joint_parameters` differ structurally from `(a, b)` on `join_projection_order`?",
                "On `admission_joint_parameters` ($\\lvert K\\rvert = 4$), all $2 \\times 2 = 4$ ordered pairs `(0,0), (0,1), (1,1), (1,0)` occur (`|N(R)| = 0`). On `join_projection_order` ($\\lvert K\\rvert = 5$), the marginals span $3 \\times 3 = 9$ pairs while only `5` occur on shared states, leaving `|N(R)| = 4` forbidden tuples.",
            ),
        ),
    },
    {
        "id": "OP-COLON",
        "filename": "OP_12_COLON_SCENE_TYPE_RATIO_DOSSIER.md",
        "symbol_display": "`:`",
        "glyphs": (":",),
        "name": "Domain-Namespace Binder, Suffix/Prefix Slice Partition & Type Signature",
        "operator_atlas_ids": "address/slice role, ratio, section signature `s : I -> K`, and quotient map signature `q : K ->> I`",
        "primary_scenes": (
            "interaction_constitution:admission_joint_parameters",
            "magnetic:electromagnetic_gauge_transport",
            "interaction_constitution:alphabet_encoding_return",
        ),
        "greek_interlocks": "`Phi` / `phi` (divisor ratio $n : k$), `rho` (modular scale ratio), `Delta` / `Theta_total`",
        "latin_counterparts": "`LAT-S` (Slice `nu[m-h:]`), `LAT-D` ($D(h) = \\sum \\nu[m-h:] - \\sum \\nu[:m-h]$), `LAT-G` (`magnetic:` and `interaction_constitution:` domain qualifier)",
        "bound_carrier": "All 33 domain identifiers `domain:scene_name` (`25` `interaction_constitution` + `8` `magnetic`), and every histogram row $\\nu = (\\nu_0, \\dots, \\nu_{m-1})$ partitioned at cut $m - h$ into suffix `nu[m-h:]` and prefix `nu[:m-h]`.",
        "bound_quotient": "For domain references: the local scene identifier `scene_ref.split(':', 1)[-1]`. For sequence slices: the suffix slice $\\nu[m-h:]$. For projective ratios: the homogeneous equivalence class $[a : b]$.",
        "bound_section": "Default namespace prefix `'interaction_constitution:' + name`, or unit-normalized projective ratio $[a/b : 1]$.",
        "bound_void": "For domain references: the domain prefix `'interaction_constitution'` or `'magnetic'`. For slices: the complementary prefix slice $\\nu[:m-h]$ satisfying $\\nu[:m-h] + \\nu[m-h:] = \\nu$. For projective ratios $[a : b]$: the common nonzero scale factor $\\lambda$ in $(\\lambda a : \\lambda b)$.",
        "exaptation_from_whole": (
            "The colon `:` serves as the exact partition hinge for both sequence cuts and domain namespaces:\n"
            "1. **Suffix/Prefix Slice Partition**: For any width-$m$ composition row $\\nu$ and cut index $h$,\n"
            "   $$D(h) = \\sum \\nu[m-h:] - \\sum \\nu[:m-h].$$\n"
            "   Placing `:` after `m-h` (`nu[m-h:]`) selects the $h$ retained suffix cells, while placing `:` before `m-h` (`nu[:m-h]`) selects the $m - h$ complementary prefix cells; their sum is total mass $N = \\sum \\nu$ and their difference is $D(h)$.\n"
            "2. **Domain-to-Equation Namespace Binding**: Every verification domain `domain:scene_name` uses `:` to bind the overarching domain (`interaction_constitution` or `magnetic`) to its finite equation system."
        ),
        "exaptation_to_siblings": (
            "Because `nu[m-h:]` and `nu[:m-h]` partition the $m$ cells of $\\nu$ into two complementary contiguous blocks across $m - h$, "
            "shifting the cut by one step ($h \\mapsto h - 1$) moves one cell $\\nu_{m-h}$ from the suffix into the prefix, "
            "yielding $D(h) - D(h-1) = 2\\nu_{m-h}$ identically for every row $\\nu$."
        ),
        "selective_null": (
            "At cut $h$, the suffix sum $A(h) = \\sum \\nu[m-h:]$ applies the covector $(0, \\dots, 0, 1, \\dots, 1)$ annihilating the $m - h$ prefix entries `nu[:m-h]`, "
            "while the prefix sum applies $(1, \\dots, 1, 0, \\dots, 0)$ annihilating the $h$ suffix entries `nu[m-h:]`. "
            "Their signed difference $D(h) = \\chi_m \\nu$ across $h = 1..m$ is invertible with zero nullspace ($|\\det T_m| = 2^{m-1} \\ne 0$)."
        ),
        "countercorollary_law": (
            "The two slices `nu[m-h:]` (suffix mask $\\mathbf{1}_{\\{m-h, \\dots, m-1\\}}$) and `nu[:m-h]` (prefix mask $\\mathbf{1}_{\\{0, \\dots, m-h-1\\}}$) "
            "are exact bitwise complements across the $m$-bit row carrier ($\\mathbf{1}_{\\mathrm{suffix}} \\oplus \\mathbf{1}_{\\mathrm{prefix}} = \\mathbf{1}_m$). "
            "In 7-bit ASCII, `:` (`0x3A` = `58` = `0b0111010`) and `'E'` (`0x45` = `69` = `0b1000101`, diagonal exposure & equilibrium `LAT-E`) are **both cyclic `[7,4,3]` Hamming codewords** satisfying `58 ^ 69 = 127` (`0x7F`)."
        ),
        "are_oeis": "Signed suffix-minus-prefix cut profile $D(h) = \\sum \\nu[m-h:] - \\sum \\nu[:m-h]$, binomial prefix/suffix composition counts $\\binom{N+m-1}{m-1}$, and within-row cut address $1 \\le h \\le m$",
        "not_oeis": "Positive compositions $\\alpha \\in \\mathbb{Z}_{>0}^m$ before unit shift and intra-row modular remainder offsets",
        "bespoke_sections_fn": _make_free_vs_coupled_operator_bespoke("colon"),
        "extra_nonclosure_note": (
            "On `admission_joint_parameters` (`|N(R)| = 0`), channel typing is unconstrained across $2 \\times 2 = 4$ states, whereas on `electromagnetic_gauge_transport` (`|N(R)| = 6`) "
            "and `alphabet_encoding_return` (`|N(R)| = 7722`), dropping the `domain:scene_name` or `(script : form : family)` qualifier conflates incompatible carriers."
        ),
        "extra_questions": (
            (
                "**Namespace Binding & Free vs. Coupled Carriers**: Why does `OP-COLON` (`:`) pair `admission_joint_parameters` (`|N(R)| = 0`) with `electromagnetic_gauge_transport` (`|N(R)| = 6`) and `alphabet_encoding_return` (`|N(R)| = 7722`)?",
                "On `admission_joint_parameters`, the two typed channels form a free $2 \\times 2 = 4$ Cartesian product (`|N(R)| = 0`), whereas on gauge and multi-script domains cross-channel invariants forbid `6` and `7722` pairs respectively—proving why `domain:scene_name` and `x : T` must bind the carrier explicitly up front.",
            ),
        ),
    },
    {
        "id": "OP-NORM-SCENE",
        "filename": "OP_13_DOUBLE_SLASH_SCENE_NORM_DOSSIER.md",
        "symbol_display": "`//s`",
        "glyphs": ("/", "/", "s"),
        "name": "Domain-Normalized Completion Ratio & Affine Contrast Bridge",
        "operator_atlas_ids": "quotient wrap (`quo`), `divmod`, `floor`, kernel pair `Eq`, section `s`, and quotient `q`",
        "primary_scenes": (
            "interaction_constitution:linear_elimination",
            "interaction_constitution:passive_storage_balance",
            "interaction_constitution:alphabet_encoding_return",
        ),
        "greek_interlocks": "All 21 typed Greek operations and all 33 verified equation domains obey the exact completion balance $U(x; J)/M(x) + E(x; J)/M(x) = 1$",
        "latin_counterparts": "`LAT-S` (domain normalization index $s$), `LAT-A` (compatible horizon), `LAT-N` (excluded complement), `LAT-Q`, `MOD`",
        "bound_carrier": "Any observation domain $K$ with available observation indices $J_{\\text{avail}}$, retained subset $J \\subseteq J_{\\text{avail}}$, and anchor state $x \\in K$.",
        "bound_quotient": "The domain-normalized completion pair $\\bigl(\\frac{U(x; J)}{M(x)}, \\frac{E(x; J)}{M(x)}\\bigr)$ where $U(x; J) = |H(x; J)| - |H(\\Omega; x)|$, $E(x; J) = |K| - |H(x; J)|$, and $M(x) = |K| - |H(\\Omega; x)| = U(x; J) + E(x; J)$.",
        "bound_section": "Fix the finite observation family and reference at positive span. For each attained fraction choose any retained subset with that fraction. This selects a representative, leaving other compatible subsets possible. The complete family realizes $(0,1)$. At zero span the quotient is undefined.",
        "bound_void": "The un-normalized ambient cardinality $|K|$, the intrinsic symmetry multiplicity $|H(\\Omega; x)| = |K| - M(x)$, and the disagreement-signature fiber partition across $J_{\\text{avail}}$.",
        "exaptation_from_whole": (
            "For positive span, `//s` compares the unresolved occurrences with all occurrences distinguishable from the reference by the full observations.\n"
            "1. **Normalized Discrimination vs. Ambiguity**: At anchor $x \\in K$, the excluded fraction $E(x; J) / M(x) = |K \\setminus H(x; J)| / (|K| - |H(\\Omega; x)|)$ records the share of distinguishable non-equivalent peers already ruled out, while the surviving compatible horizon $H(x; J) = K \\setminus (K \\setminus H(x; J))$ keeps all candidate alternatives still consistent with $J$.\n"
            "2. **Signed contrast.** Put $D(J; x) = 2|H(x; J)| - |K|$. The count identity remains valid even at zero span.\n"
            "$$(D_{\\text{empty}} - D_{\\text{full}})\\,U(x; J) = (D(J; x) - D_{\\text{full}}(x))\\,M(x).$$"
        ),
        "exaptation_to_siblings": (
            "At fixed positive span and known full contrast, $D-D_{\\text{full}}=2U$ converts either observation into the other. At zero span the identity reduces to zero on both sides."
        ),
        "selective_null": (
            "Domain normalization subtracts the irreducible joint horizon $|H(\\Omega; x)|$ from both $|H(x; J)|$ ($U(x; J) = |H(x; J)| - |H(\\Omega; x)|$) and $|K|$ ($M(x) = |K| - |H(\\Omega; x)|$). "
            "Thus `//s` measures ambiguity **strictly relative to what the full observation set $J_{\\text{avail}}$ can distinguish**, never manufacturing a false singleton when $|H(\\Omega; x)| > 1$."
        ),
        "countercorollary_law": (
            "For every observation subset $J$ at a reference with $M(x)>0$, the normalized fractions sum to one. The unnormalized difference remains valid at zero span.\n"
            "$$\\frac{U(x; J)}{M(x)} + \\frac{E(x; J)}{M(x)} = 1, \\qquad D(J; x) - D_{\\text{full}}(x) = 2\\,U(x; J).$$"
        ),
        "are_oeis": "Signed contrast profile $D(J; x) = 2\\lvert H(x; J)\\rvert - \\lvert K\\rvert$, slice index $s = N + m - 1$, and Euclidean floor quotient $\\lfloor n/k \\rfloor$",
        "not_oeis": "Modular remainder $n \\bmod M(x)$ and observation-subset binomial counts $\\binom{\\lvert J_{\\text{avail}}\\rvert}{k}$",
        "bespoke_sections_fn": _bespoke_op_norm_scene_boundary_guard,
        "extra_nonclosure_note": (
            "Whenever $M(x) = \\lvert K\\rvert - \\lvert H(\\Omega; x)\\rvert > 0$, `//s` places $(U/M, E/M)$ on the unit interval $U/M + E/M = 1$; "
            "at the singleton or pure-gauge boundary $M(x) = 0$ ($\\lvert H(\\Omega; x)\\rvert = \\lvert K\\rvert$), `scene_completion_balance` returns `(U, M) = (0, 0)` directly rather than dividing `0/0`."
        ),
        "extra_questions": (
            (
                "**Singleton-Carrier Boundary Guard (`M(x) = 0`) vs. Unit-Simplex Balance (`U/M + E/M = 1`)**: Why does `//s` divide by $M(x) = \\lvert K\\rvert - \\lvert H(\\Omega; x)\\rvert$ rather than $\\lvert K\\rvert$, and what happens when $\\lvert H(\\Omega; x)\\rvert = \\lvert K\\rvert$?",
                "At zero power the full record excludes one, two or three inputs from the comparison with the reference. The three unresolved fractions are 26/74, 25/73 and 24/72. At zero span `scene_completion_balance` returns counts (0, 0). Their quotient is undefined.",
            ),
        ),
    },
)


# ============================================================================
# 2. SHARED CONCEPT SPECIFICATIONS (`CONCEPTS/`)
# ============================================================================

CONCEPT_DOSSIER_SPECS: tuple[dict[str, Any], ...] = (
    {
        "id": "CONCEPT-SCENE",
        "filename": "SCENE_DOSSIER.md",
        "symbol_display": "`SCENE` ($K$, Complemented Domains)",
        "glyphs": ("S", "K"),
        "name": "Finite Verification Domains K and Self-Complementing Partition Structure",
        "operator_atlas_ids": "logical complement, bitwise complement, fixed-carrier set complement, kernel pair `Eq`, and Hamming syndrome",
        "primary_scenes": (
            "interaction_constitution:alphabet_encoding_return",
            "interaction_constitution:passive_storage_balance",
            "interaction_constitution:linear_elimination",
        ),
        "greek_interlocks": "`sigma` (`(2^w - 1) ^ x`), `Eta_unit` (`(((2^w - 1) ^ x) + 1) mod 2^w`), `epsilon` & `kappa` (`w = kappa(w) ^ epsilon(w)`), `chi` (signed indicator)",
        "latin_counterparts": "`LAT-S` (canonical section & domain index), `LAT-H` (compatible horizon $H(x; J)$), `LAT-N` (excluded complement $K \\setminus H(x; J)$), `LAT-G` (grounded harmonic offset)",
        "bound_carrier": (
            "All 33 verified equation domains (`|K|` from 3 in `ancilla_counterexample` to 244 in `thermochemical_sign`), "
            "all 21 typed Greek operations (`|K(op)|` from 15 to 256), "
            "the 117-glyph character encoding domain, the 256-row 3-input Boolean truth-table domain, "
            "the 64-row coupled-constant domain, and the 128-state 7-bit register `w` paired with its bitwise complement `0x7F ^ w`."
        ),
        "bound_quotient": (
            "At any anchor $x \\in K$ and retained observation subset $J \\subseteq J_{\\text{avail}}$, the domain partitions $K$ into the compatible horizon "
            "$H(x; J) = \\{y \\in K : q(J; y) = q(J; x)\\}$ and its complementary excluded set "
            "$K \\setminus H(x; J) = \\{y \\in K : q(J; y) \\ne q(J; x)\\}$."
        ),
        "bound_section": (
            "The disagreement-signature fiber partition across $J_{\\text{avail}}$, "
            "where each candidate $y \\in K$ is indexed by its exact disagreement subset `signature(y) = {j in J_avail : q(j; y) != q(j; x)}`, "
            "and `fibers[frozenset()] = H(Omega; x)` is the zero-disagreement equilibrium fiber."
        ),
        "bound_void": (
            "The unresolved alias fiber $H(x; J) \\setminus H(\\Omega; x)$ of size $U(x; J) = |H(x; J)| - |H(\\Omega; x)|$ "
            "(consisting of all candidates $y \\in K$ whose disagreement signature `signature(y)` is non-empty on $J_{\\text{avail}}$ yet disjoint from $J$: "
            "`signature(y) & J == frozenset()`), plus the intrinsic symmetry fiber $H(\\Omega; x)$ whenever $|H(\\Omega; x)| > 1$."
        ),
        "exaptation_from_whole": (
            "**Scene as Joint Reference Context (`Contain + Exclusion = Scene Context`)**: A `SCENE` $\\mathcal{S} = (K, \\{O_j\\}_{j \\in \\Omega})$ is a finite verification chart of the declared candidate set and observation family held together (`K = H(x; J) \\sqcup (K \\setminus H(x; J))`). Intersecting what readings $J \\subseteq \\Omega$ do not exclude narrows *inward* to compatible possibilities (`BETWIXT` & `BECAUSE` co-holding set tested by removal enlargement $H(x; J \\setminus \\{j\\}) \\supsetneq H(x; J)$, [`METHODS.md`](dossier://METHODS.md) §2 `M7`), while differences defined in a common additive space satisfy the anti-parent cocycle $\\delta_{\\gamma \\leftarrow \\alpha}(x) = \\delta_{\\gamma \\leftarrow \\beta}(x) + \\delta_{\\beta \\leftarrow \\alpha}(x)$ and cross-scene continuations stand on an explicit transition carrier $A_T$ (`s: A_T -> K, t: A_T -> K'`). Across five concrete levels, $K$ forms a self-complementing binary partition:\n"
            "1. **7-Bit Register Complement & Shared Code Core**: Every 7-bit register state $w \\in \\{0..127\\}$ pairs with its bitwise complement $w' = \\mathtt{0x7F} \\oplus w = 127 - w$, satisfying $w + w' = 127$ and $\\mathrm{wt}(w) + \\mathrm{wt}(w') = 7$. Because `0x7F = 127` lies in the 8-element shared `[7,3,3]` core `{0, 25, 45, 52, 75, 82, 102, 127}`, complementing all 7 bits preserves both standard and cyclic `[7,4,3]` codewords.\n"
            "2. **8-Seat Boolean Truth-Table Complement**: Every 3-input Boolean truth table `mask` $\\in \\{0..255\\}$ pairs with its bitwise output complement `255 ^ mask`, while its Algebraic Normal Form (`ANF`) separates affine terms (`wt <= 1`) from nonlinear synergy terms (`wt > 1`).\n"
            "3. **Carrier Indicator & Signed-Character Complement**: Inside any domain $K$, the indicator vector of compatible states $\\mathbf{1}_{H(x; J)} \\in \\{0,1\\}^K$ and the indicator vector of excluded states $\\mathbf{1}_{K \\setminus H(x; J)}$ are exact bitwise complements:\n"
            "   $$\\mathbf{1}_{K \\setminus H(x; J)}(y) = 1 \\oplus \\mathbf{1}_{H(x; J)}(y), \\qquad \\chi_{K \\setminus H(x; J)}(y) = -\\chi_{H(x; J)}(y) \\in \\{-1, +1\\},$$\n"
            "   and joining two observations with signed indicators $\\chi_0, \\chi_1$ gives $\\chi_{H_0 \\cap H_1} = \\frac{\\chi_0 \\chi_1 + \\chi_0 + \\chi_1 - 1}{2}$.\n"
            "4. **Reverse-Complement Histogram Profile**: Reversing a histogram row $\\nu \\mapsto \\nu^{\\mathrm{rev}}$ reverses and negates its entire signed contrast profile: $D(\\nu^{\\mathrm{rev}})_h = -D(\\nu)_{m-h}$ (with $D_0 = -D_m = -N$).\n"
            "5. **Complementary Floor and Ceiling Sections**: On `{0, ..., B-1}`, the $m$ attained floor positions $V(m, B; x) = \\lfloor B x / m \\rfloor$ and the $n = B - m$ omitted ceiling positions $H(m, B)(j) = \\lfloor (B j - 1)/(B - m) \\rfloor$ partition `{0, ..., B-1}` disjointly, shifting each attained element by $V(m, B; x) - x = \\beta(m, B; x)$."
        ),
        "exaptation_to_siblings": (
            "Because a verification domain $K$ partitions cleanly into compatible states $H(x; J)$ and excluded states $K \\setminus H(x; J)$, "
            "it defines the **domain-normalization capacity** $M(x) = |K| - |H(\\Omega; x)| = U(x; J) + E(x; J)$ co-present in [`CONCEPTS/INDEX_DOSSIER.md`](dossier://CONCEPTS/INDEX_DOSSIER.md) and `OP-NORM-SCENE` (`//s`). "
            "Without a declared domain $K$, complementation `!` lacks a finite normalization denominator $M(x)$."
        ),
        "selective_null": (
            "With disagreement bitsets $\\Sigma(x; y) = \\{j \\in J_{\\text{avail}} : q(j; y) \\ne q(j; x)\\}$, restricting observations to a subset $J \\subseteq J_{\\text{avail}}$ applies the bitwise projection mask $\\Sigma(x; y) \\mapsto \\Sigma(x; y) \\cap J$. "
            "Every candidate $y$ whose disagreements lie purely in the omitted observations $J_{\\text{avail}} \\setminus J$ maps to the empty mask `frozenset()` and enters the unresolved alias shell $H(x; J) \\setminus H(\\Omega; x)$; "
            "adjoining $J_{\\text{avail}} \\setminus J$ turns those masked disagreement bits back on, moving all $U(x; J)$ aliases into the excluded complement $K \\setminus H(x; J_{\\text{avail}})$."
        ),
        "countercorollary_law": (
            "**Finite-domain counting conservation**: For any finite domain $K$, anchor $x \\in K$, available observations $J_{\\text{avail}}$, and retained subset $J \\subseteq J_{\\text{avail}}$:\n"
            "$$U(x; J) + E(x; J) = M(x), \\qquad (D_{\\text{empty}} - D_{\\text{full}})\\,U(x; J) = (D(J; x) - D_{\\text{full}}(x))\\,M(x),$$\n"
            "where $D_{\\text{empty}} = |K|$, $D_{\\text{full}}(x) = 2|H(\\Omega; x)| - |K|$, and $D(J; x) = 2|H(x; J)| - |K| = |H(x; J)| - |K \\setminus H(x; J)|$. "
            "At $J = \\varnothing$, $(U, E) = (M(x), 0)$; at $J = J_{\\text{avail}}$, $(U, E) = (0, M(x))$."
        ),
        "are_oeis": "Dyadic register powers $2^w$, width-$w$ ones'-complement $(2^w - 1) \\oplus x$, signed contrast profile $D(h)$, and `[7,4,3]` / `[8,4,4]` Hamming weight enumerators",
        "not_oeis": "All-ones Mersenne masks $2^w - 1$ and variable-modulus Euclidean remainder fibers $n \\bmod m$",
        "sec1_title": "## 1. Overview, Intuition & Concrete Scene Witness",
        "sec2_title": "## 2. Mathematical Specification (Carrier, Horizons, Signatures & Split Exactness)",
        "sec3_title": "## 3. Five-Level Self-Complementing Partition Structure & Conservation Laws",
        "bespoke_sections_fn": _bespoke_concept_scene_sections,
        "sec4_heading_body": "Anchor Ambiguity Resolution, Boundary Conditions & Scope Guard",
        "sec5_heading_body": "Related Dossiers, Sequence Bridges & Self-Check Verification",
        "extra_nonclosure_note": (
            "Across all `33` verified scenes (`1 + 1 + 4 + 16 + 11 = 33`) and `21` typed Greek operations (`4 + 2 + 8 + 7 = 21`), "
            "five distinct complement operations (`0x7F ^ c`, `(2^w-1) ^ x`, `K \\ H(x; J)`, `N(R)`, and floor/ceiling section swap) act on separate carriers and never interchange without an explicit intertwiner. "
            "On binary relations $R \\subseteq \\{0,1\\}^n$, coordinatewise-AND positive Horn closure fabricates `28` false words on `[7,4,3]` and `36` on `[8,4,4]`, whereas complement polarization $\\iota(x) = (x, \\mathbf{1}_n \\oplus x)$ yields `0` hallucinations; under row restriction $R' \\subseteq R$, target determinism holds monotonically while count independence $\\Delta(x,y) = 0$ holds across all `16` $2\\times 2$ survival masks $H \\in \\{0,1\\}^{2\\times 2}$ iff $\\det H = 0$; and non-metric relabeling equivalence $g = \\pi \\circ f$ holds iff $\\ker f = \\ker g$ (`5,056 / 65,536` 4-state function pairs)."
        ),
        "extra_questions": (
            (
                "**Five-Archetype Scene Partition (`1 + 1 + 4 + 16 + 11 = 33`)**: How do the 33 verified equation scenes partition into five mutually exclusive Null-Place Archetypes, and which single scenes realize Archetype I and Archetype II?",
                "The 33 scenes partition as `1 + 1 + 4 + 16 + 11 = 33`: **Archetype I (`1`)** is `holonomy_not_emission` ($E = 0,\\; \\lvert N(R)\\rvert = 0$, total boundary annihilation); **Archetype II (`1`)** is `admission_joint_parameters` ($\\lvert N(R)\\rvert = 0,\\; E > 0,\\; \\lvert H(\\Omega)\\rvert = 1$, free $2 \\times 2 = 4$ Cartesian product); **Archetype III (`4`)** comprises uniform positive-alias fiber bundles ($U_{\\min} > 0,\\; \\lvert H(\\Omega)\\rvert = 1$); **Archetype IV (`16`)** comprises mixed regular/singular rank-drop strata ($U_{\\min} = 0 < U_{\\max},\\; \\lvert H(\\Omega)\\rvert = 1$); and **Archetype V (`11`)** comprises scenes with a surviving internal gauge/symmetry nullspace ($\\max \\lvert H(\\Omega)\\rvert > 1$).",
            ),
            (
                "**Why Vanishing Contingency Cells Break Boolean `XOR` Closure**: Around an anchor $x \\in K$ with 4-cell signature partition $(F_\\varnothing, F_{\\{1\\}}, F_{\\{0\\}}, F_{\\{0,1\\}})$, why, when the other two off-core cells are inhabited, does a vanishing off-core cell ($U_2 = \\lvert F_{\\{0\\}}\\rvert = 0$ or $E_{12} = \\lvert F_{\\{0,1\\}}\\rvert = 0$) prevent the inhabited disagreement signatures from forming a Boolean subgroup under symmetric difference?",
                "Because $x \\in F_\\varnothing$ ensures $\\varnothing \\in \\mathrm{im}(\\Sigma_x)$, any $\\triangle$-closed subset of $\\mathcal{P}(\\{0, 1\\}) \\cong \\mathbb{F}_2^2$ must be a linear subspace of size $1, 2,$ or $4$. When exactly one of $F_{\\{0\\}}$ or $F_{\\{0,1\\}}$ vanishes while the other two non-empty signatures survive ($3$ inhabited cells total), their symmetric difference ($\\{1\\} \\triangle \\{0,1\\} = \\{0\\}$ or $\\{1\\} \\triangle \\{0\\} = \\{0,1\\}$) lands in the empty fourth cell, forcing `xor_gap = 1`.",
            ),
            (
                "**Berkson $2\\times 2$ Restriction Minor, Adaptive Probing & Kernel Bijection**: Under row restriction $R' \\subseteq R$, contrast functional determinism with count independence $\\Delta(x,y) = 0$, compare Bellman adaptive depth against static hitting width on `[[0,0,0,0],[0,0,1,1],[1,0,0,2],[1,1,0,3]]`, and state when $g = \\pi \\circ f$ holds for a bijection $\\pi$.",
                "Restricting rows $R' \\subseteq R$ preserves functional target determinism monotonically, whereas integer count factorization $\\Delta(0,0) = N H_{00} - R_0 C_0$ equals $\\det H = H_{00}H_{11} - H_{01}H_{10}$ (`-1` on collider $X + Y \\le 1$). On the 4-row witness table, every 2-column static projection collides at least one target pair (`static width = 3`), whereas querying column `0` first and branching to column `2` (if `0`) or column `1` (if `1`) resolves all targets in `2` queries. Across any carrier $X$, a bijection $\\pi : \\operatorname{im}(f) \\to \\operatorname{im}(g)$ with $g = \\pi \\circ f$ exists (uniquely) if and only if $\\ker f = \\ker g$.",
            ),
        ),
    },
    {
        "id": "CONCEPT-INDEX",
        "filename": "INDEX_DOSSIER.md",
        "symbol_display": "`INDEX` ($j \\leftrightarrow (\\nu, h)$, $V = x + \\beta$, $a(n)$)",
        "glyphs": ("i", "j", "h", "s"),
        "name": "Bijective Indexing, Positional Gap-Shift & Least-Base Family Sequence",
        "operator_atlas_ids": "index/subscript address role, discrete log/phase index `ind`, Euclidean `divmod`, and combinadic rank/unrank",
        "primary_scenes": (
            "interaction_constitution:admission_joint_parameters",
            "interaction_constitution:alphabet_encoding_return",
            "magnetic:section_independent_calibration",
        ),
        "greek_interlocks": "`beta` ($\\beta(m, B; x) = \\lfloor(B-m)x/m\\rfloor$ gap shift of index $x$), `kappa` ($\\kappa(m; u, h)$), `chi` ($\\chi_m(u,h)$), `psi` ($2x + b$ dyadic index tree)",
        "latin_counterparts": "`LAT-I` (instance coordinate $i$), `LAT-J` (linear sequence index $j$), `LAT-S` (slice index $s = N + m - 1$), `LAT-H` (within-row address $1 \\le h \\le m$), `LAT-G` (`123456789ABCDEF{0|G}` slot 15)",
        "bound_carrier": (
            "The five interlocked indexing strata:\n"
            "1. **Domain-Normalization Index**: `s` in `//s`, normalizing $U(x; J)$ and $E(x; J)$ by $M(x)$ across all 33 verified equation domains and 21 typed Greek operations.\n"
            "2. **Tetrahedral Slice & Combinadic Address**: $j \\ge 0 \\leftrightarrow (\\nu, h)$ via `encode(nu, h)` and `decode(j)` (verified for $j = 0..24999$).\n"
            "3. **Ordinal-to-Value Gap-Shift Index**: $x \\in \\{0..m-1\\} \\mapsto V(m, B; x) = x + \\beta(m, B; x)$.\n"
            "4. **16-Place Display Ordinal Index**: `position` $\\in \\{0..15\\}$ distinguishing `'0'` and `'G'` at slot 15.\n"
            "5. **Prime-to-Least-Base Family Index Sequence**: $n \\mapsto (p_n, a(n))$ with $a(4) = 10$ for $p_4 = 7$ ([`Q/Q_DOSSIER.md`](dossier://Q/Q_DOSSIER.md))."
        ),
        "bound_quotient": (
            "The coordinate lookup map $q_{\\text{index}} : \\text{Index} \\to \\text{Value}$ "
            "(such as $j \\mapsto a(j) = D(\\nu)_{h-1}$, $x \\mapsto V(m, B; x) = \\lfloor B x / m \\rfloor$, or `position = 15` $\\mapsto$ `'0'` / `'G'`)."
        ),
        "bound_section": (
            "The combinadic inverse `encode(nu, h) -> j` ("
            "$j = \\mathrm{slice\\_start}(s) + \\mathrm{block\\_start}(s, k) + m \\cdot \\mathrm{lex\\_rank}(\\mathrm{bars}, s) + h - 1$ with $s = N + m - 1, k = m - 1$), "
            "or the first-occurrence inverse $p_n \\mapsto a(n) = \\min\\{b \\ge 2 : A_{\\text{companion}}(b) = p_n\\}$ in [`Q/Q_DOSSIER.md`](dossier://Q/Q_DOSSIER.md)."
        ),
        "bound_void": (
            "**Two Index Separation Laws**:\n"
            "1. *Ordinal position never determines cardinal value or operational validity*: in `123456789ABCDEF{0|G}`, `'0'` and `'G'` both occupy slot `15`, yet `'0'` yields `('defined', 0)` while `'G'` yields `('undefined', 'not-a-hexadecimal-digit')` and stands in `LAT-G`'s three equation domains.\n"
            "2. *The occurrence identifier stays outside the tested observation set*: including the raw state identifier itself as an observation would collapse every fiber to $|H| = 1$ by tautology instead of testing whether the defining equations separate the states."
        ),
        "exaptation_from_whole": (
            "How indexing arises from structural complements across the three core mechanisms:\n"
            "1. **Positional Gap-Shift Law**: When $m$ attained slots and $n = B - m$ omitted gap slots share a $B$-element range `{0, ..., B-1}`, the $x$-th attained element does not sit at index $x$; it sits at\n"
            "   $$V(m, B; x) = x + \\beta(m, B; x), \\qquad \\beta(m, B; x) = \\left\\lfloor \\frac{(B - m) x}{m} \\right\\rfloor = \\#\\{h \\in H(m, B) : h < V(m, B; x)\\}.$$\n"
            "   Thus $V(m, B; x) - x = \\beta(m, B; x)$ counts the exact number of omitted gap elements sitting below $V(m, B; x)$.\n"
            "2. **Stars-and-Bars Marked-Bar Index Formula**: Representing a weak composition $\\nu$ of $N$ into $m$ parts by its $k = m - 1$ divider bar positions $b_0 < b_1 < \\dots < b_{k-1} \\in \\{0, \\dots, s-1\\}$ ($s = N + m - 1$) lets $D(h)$ be computed directly from the single bar index $b_{k-h}$ without summing $\\nu$:\n"
            "   $$D(h) = s + k - 2\\,b_{k - h} - 2\\,h \\qquad (\\text{with } b_{-1} = -1 \\text{ at } h = k + 1).$$\n"
            "3. **Canonical Least-Base Family Index Sequence** ([`Q/Q_DOSSIER.md`](dossier://Q/Q_DOSSIER.md)): Mapping each base $b \\ge 2$ to the least odd prime $p$ having $b$ as a primitive root (`3, 5, 0, 3, 11, 5, 3, 0, 7, ...` for $b = 2..10$, with perfect squares $b = 4, 9$ mapped to `0`) isolates $b = 10$ as the first base where $p_4 = 7$ appears, placing `(m, b) = (7, 10)` at index `n = 4` of $a(n) = 2, 3, 10, 6, 15, 91, 21, 120, 55, \\dots$."
        ),
        "exaptation_to_siblings": (
            "1. The bijective pair `encode(nu, h) <-> decode(j)` flattens the multi-index `(slice s, width m = k+1, bar-rank r, address h)` into one nonnegative integer index $j \\ge 0$ emitting a single bijectively indexed 1D integer sequence $a(j)$.\n"
            "2. The slice index $s = N + m - 1$ (`slice_start(s) = s * 2^(s-1)`, `slice_length(s) = (s+2) * 2^(s-1)`) defines exact dyadic block boundaries shared across `LAT-S`, `+`, and `*`."
        ),
        "selective_null": (
            "(1) **Value Projection vs. Index Retention**: Mapping $(j, a(j)) \\mapsto a(j)$ discards the index $j$, merging all positions with equal values (e.g. $a(0) = a(2) = a(3) = 0$) into one fiber, while retaining $j$ via `decode(j) = (nu, h)` recovers the full `(histogram, address)` pair; "
            "(2) **Display Slot Projection**: Querying only ordinal slot `position = 15` merges `'0'` and `'G'` into a 2-element fiber ($U = 1$), whereas querying the hexadecimal numeric evaluation separates `'0'` uniquely."
        ),
        "countercorollary_law": (
            "In $D(h) = s + k - 2\\,b_{k-h} - 2\\,h$, every unit increase in bar index $b_{k-h} \\mapsto b_{k-h} + 1$ (shifting one unit from the suffix to the prefix) or address $h \\mapsto h + 1$ decreases $D(h)$ by `2`. "
            "Under row reversal $r \\mapsto m - 1 - r$, bar indices reflect as $b_i \\mapsto (s - 1) - b_{k - 1 - i}$, negating $D(h)$ to $-D(m - h)$."
        ),
        "are_oeis": "Dyadic slice start $B(s) = s \\cdot 2^{s-1}$, slice length $L(s) = (s+2)2^{s-1}$, tetrahedral combinadic coordinates $(s, k, h)$, and the least-base relational family sequence $a(n) = 2, 3, 10, 6, 15, 91, 21, 120, 55, \\dots$ ([`Q/Q_DOSSIER.md`](dossier://Q/Q_DOSSIER.md))",
        "not_oeis": "Least prime admitting primitive root $b$ including $p = 2$ (whereas the reptend companion excludes $2$ and sends squares $b = k^2 \\mapsto 0$) and intra-block remainder `offset = t % m` in `decode(j)`",
    },
    {
        "id": "CONCEPT-EQUIPOISE",
        "filename": "EQUIPOISE_DOSSIER.md",
        "symbol_display": "`EQUIPOISE` ($\\{3,6,9\\}$, $E(h) = m y(h) - d$, $\\operatorname{Eqp}_{(O,E)}$ & Spinodal Flow)",
        "glyphs": ("E", "=", "0", "P", "3", "6", "9", ",", "]"),
        "name": "Balanced Equilibrium Across Code Towers, Centered Displays, Mutually Constraining Systems, Relative Motion & Spinodal Phase Separation",
        "short_title": "Balanced Equilibrium Across Code Towers, Centered Displays & Spinodal Flow",
        "operator_atlas_ids": "equality (`=`), kernel pair `Eq`, complementary projectors $P + Q = I$, graph Laplacian $L = B W B^T$, `[8,4,4]`/`[7,4,3]` codes, and `{3, 6, 9}` wall cuts",
        "primary_scenes": (
            "interaction_constitution:passive_storage_balance",
            "magnetic:section_independent_calibration",
            "interaction_constitution:linear_elimination",
        ),
        "greek_interlocks": "`Delta` (zero-sum cycle difference `(b-a, c-b, a-c)`), `Theta_total` (total sum $d = \\sum y(h)$ subtracted in $E(h) = m y(h) - d$), `kappa` & `epsilon` (`[8,4,4]` $f = C_r \\oplus \\nabla_r f$), `chi` (signed balance $D(h) = 0$)",
        "latin_counterparts": "`DIGIT-3`, `DIGIT-6`, `DIGIT-9` (`{3, 6, 9}` cuts $\\leftrightarrow$ `'L', 'I', 'F'` under `0x7F ^ c`), `OP-COMMA` (`,`), `OP-PAREN` (`()` / `)(`), `LAT-E` (`'E' ^ ':' = 0x7F`), `LAT-B` (`'B' ^ '=' = 0x7F`), `LAT-P` (`'P' ^ '/' = 0x7F`), `CONCEPT-SCENE` (`//s`)",
        "bound_carrier": (
            "Unites nine mathematical realizations of equilibrium:\n"
            "1. **Layer-Break Cuts at `{3, 6, 9}` Across `1/3, 2/3, 1` in `[10, 6, 4]` $\\leftrightarrow$ `[8, 4, 4]` $\\leftrightarrow$ `[7, 4, 3]`**: On the 10-slot carrier `0..9`, the 7 attained positions $V = \\{0, 1, 2, 4, 5, 7, 8\\}$ split into three interval layers `[0, 1, 2]`, `[4, 5]`, `[7, 8]` separated by the omitted gap set $C = \\{3, 6, 9\\}$ at normalized fractions `1/3, 2/3, 1`.\n"
            "2. **Centered Integer Equilibrium Display $E(h) = m y(h) - d$ on Typed Codomain $Y_E$**: For any width-$m$ display vector $y = (y_0, \\dots, y_{m-1}) \\in \\mathbb{Z}^m$ with total $d = \\sum_{h=0}^{m-1} y(h)$, the centered equilibrium vector $E(h) = m y(h) - d$ satisfies $\\sum_{h=0}^{m-1} E(h) = 0 \\in Y_E$ and $E(h) \\equiv -d \\pmod m$, keeping display equilibrium $0 \\in Y_E$, cocycle residual identity $0 \\in Y_R$, and Euclidean remainder $r = 0$ strictly separated on their own typed carriers.\n"
            "3. **9-Slot Centered Frame with Opposite-Contact Involution**: A 9-position frame centered at index `s = 4` (`L = R = 4` flanking slots, signed center `2s - (N-1) = 0`, ratio `4/8 = 1/2`), balanced by the 8-element fixed-point-free opposite-contact involution $\\delta \\in \\{-4,-3,-2,-1,1,2,3,4\\}$, $o(\\delta) = -\\delta$.\n"
            "4. **Mutually Constraining Observation Families $\\operatorname{Eqp}_{(O,E)}$**: For observation maps $O_i : K \\to Y_i$ with joint compatibility relation $E_D \\subseteq \\prod_{i \\in I} Y_i$, the equilibrium locus $\\operatorname{Eqp}_{(O,E)} = \\{x \\in K : (O_i(x))_{i \\in I} \\in E_D\\}$ lets arrays constrain each other directly via witnessed cross-relations and impossible joint pairs $N(R) = U(R) \\setminus A(R)$ without imposing artificial ambient container walls.\n"
            "5. **Joint Zero-Disagreement Core $H(\\Omega; x)$**: States $y \\in K$ with empty disagreement signature across all available observations ($U(x; J) = 0$, $E(x; J) = M(x)$).\n"
            "6. **Extended `[8,4,4]` Codeword Equilibrium & `[7,4,3]` Pinned Puncture Residual**: Every 8-bit word $f \\in \\mathbb{F}_2^8$ decomposes uniquely at pin $r$ into its even-parity zero-moment `[8,4,4]` codeword $C_r \\in \\mathrm{RM}(1,3)$ (`parity = 0, moment = 0`) and its `[7,4,3]` puncture residual $\\nabla_r f = (1+S)e_r + e_{r+s}$ ($f = C_r \\oplus \\nabla_r f$).\n"
            "7. **Relative Motion Decomposition**: Relative displacement $D - h = m(q' - q) + (r' - r)$, step-cut mass difference $D(h) - D(h-1) = 2\\nu_{m-h}$, two-path transport residual $R_{(c,d)}$, bilinear finite difference $\\Delta F = C\\Delta E + E\\Delta C + \\Delta C\\Delta E - \\Delta S$, and energy-conserving skew-symmetric quadratic advection $N_i(a) = -\\sum_{j,k} C_{ijk} a_j a_k$ ($C_{ijk} = -C_{kji}$, $a \\cdot N(a) = 0$).\n"
            "8. **Penumbral Precipitation & Conserved Cahn–Hilliard Spinodal Flow**: Discrete alias precipitation $\\Delta E(x; J) = -\\Delta U(x; J)$ as new observations shrink $H(x; J) \\setminus H(\\Omega; x)$, together with conserved gradient flow $c_t = -\\gamma L \\nabla\\Psi(c)$ across the spinodal threshold $a_\\lambda = \\frac{\\theta}{c_0(1-c_0)} - 2 + \\kappa\\lambda = 0$.\n"
            "9. **Scale-Symmetric, Dual-Face & All-Splits Lever Equipoise**: Unites the scale-symmetric count form $\\Delta = \\lfloor \\mu x_0/W\\rfloor - \\lfloor C/W\\rfloor = \\lfloor \\mu x_L/M\\rfloor - \\lfloor C/M\\rfloor$ ($\\Delta \\equiv -C\\cdot W^{-1} \\pmod\\mu$, rung decrement $c = \\lceil C/W\\rceil < k/3 + 1$), shared dual-face mass $\\Delta + \\bar{\\Delta} = \\mu$ ($W\\Delta = \\mu u - C$ vs. $W\\bar{\\Delta} = \\mu\\bar{u} + Z$, $\\bar{\\Delta} > 0$ for $\\mu > 0$), dual bend ratios $(P, \\bar{P})$, negative staircase bound $w \\le S(L+1, k)/(3^k - 2^L) - 1$, count-vs.-size criterion $(a+2)k^2 > 2x_0$, Whole/Sub tree return $3\\Delta_r = 3\\Delta_s - (u_s+1) + \\xi\\mu_r$ ($r = 1s$, $\\xi \\in \\{0,1,2\\}$), calibrated $H$-field convolutions $\\mathrm{bits}(u)_k \\oplus r_k \\oplus \\delta_k = 0$ (`m = 8` hitting `1..7` once each; `m = 16` XOR-convolutions `276 + 180 + 20 = 476`; $\\sigma = \\tau$ through $17{,}087{,}914$, cycles in $\\mathbb{Z}$ of length $\\le 6{,}820{,}118$ equal to the `5` known cycles), and the lifted 5-tuple nines-complement involution $J(S, U, A, c, z) = (\\Omega\\setminus S, 27-U, 9-A, 2-c, 1-z)$ (`999,999` carry coboundary inverse) & Markov flux split $J = \\frac{1}{2}(J+J^T) + \\frac{1}{2}(J-J^T)$."
        ),
        "bound_quotient": (
            "1. **Layer-Break Shift & Code Parity Checks**: Gap counter $\\beta(7, 10; x) = \\lfloor 3x/7 \\rfloor \\in \\{0, 1, 2, 3\\}$ indexing transitions across the `{3, 6, 9}` cuts (`1/3, 2/3, 1`), paired with the 4 parity checks of `[10,6,4]` / `[8,4,4]` and 3 parity checks of `[7,4,3]`.\n"
            "2. **Centered Display Projection**: $q_{\\mathrm{eq}}(y) = E = (m y_0 - d, \\dots, m y_{m-1} - d)$ satisfying $\\sum_{h=0}^{m-1} E(h) = 0$.\n"
            "3. **Compatibility & Codeword Projections**: $q_{(O,E)}(x) = [(O_i(x))_{i \\in I} \\in E_D]$ selecting $\\operatorname{Eqp}_{(O,E)}$, signature projection $\\Sigma(x; y) \\cap J$, and $q_{\\mathrm{RM}}(f; r) = C_r = f \\oplus \\nabla_r f \\in \\mathrm{RM}(1,3)$."
        ),
        "bound_section": (
            "1. **Floor-Section Embedding Across `{3, 6, 9}`**: $s_{7,10}(x) = \\lfloor 10x/7 \\rfloor = x + \\beta(7, 10; x) \\in V = \\{0, 1, 2, 4, 5, 7, 8\\}$, embedding `[7,4,3]` ($|V|=7$) and `[8,4,4]` ($q_0..q_7 = (0,1,2,4,5,7,8,10)$) inside `[10,6,4]`.\n"
            "2. **Exact Display Reconstruction Section**: Given centered equilibrium vector $E$ and conserved total $d = \\sum_{h=0}^{m-1} y(h)$, $s(E, d)_h = (E(h) + d)/m = y(h)$.\n"
            "3. **Centered Frame & Uniform Spinodal Equilibrium**: Unfilled center pivot $s = 4$ with balanced flanks $L = R = 4$, and uniform concentration $c_i = c_0 = \\frac{1}{n}\\sum_j c_j \\in \\ker(L)$."
        ),
        "bound_void": (
            "Four non-zero structures preserved inside equilibrium rather than collapsed:\n"
            "1. **Omitted Layer-Break Cuts `C = {3, 6, 9}` at `1/3, 2/3, 1`**: The floor section $V = \\{0, 1, 2, 4, 5, 7, 8\\}$ omits `3, 6, 9`, separating `[0, 1, 2]`, `[4, 5]`, `[7, 8]` and marking three abstraction boundaries: stripping semantic truth models to retain syntactic derivations at `3`, stripping concrete element representations to retain signature arities at `6`, and lifting strict set equality to higher path spaces at `9`.\n"
            "2. **Typed Zero Separation**: Display equilibrium $0 \\in Y_E$, cocycle residual identity $0 \\in Y_R$, and Euclidean remainder $r = 0$ occupy separate typed carriers and are never conflated without an explicit intertwiner.\n"
            "3. **Internal Circulation Under Zero Vertex Net Balance**: On a directed 3-cycle `(0->1, 1->2, 2->0)`, a unit circulation `(1, 1, 1)` has zero net divergence at every vertex (`inflow - outflow = 0`) and zero endpoint potential sum, yet its internal flow state `(1, 1, 1)` is strictly non-zero.\n"
            "4. **Conserved Total $d = \\sum y(h)$ & Pin $r$**: Centering $E(h) = m y(h) - d$ kills uniform shifts $y(h) \\mapsto y(h) + c$, so $d$ must be kept alongside $E$; similarly, in $f = C_r \\oplus \\nabla_r f$, changing pin $r \\mapsto r'$ shifts $C_r \\mapsto C_{r'}$ whenever the syndrome is non-zero."
        ),
        "exaptation_from_whole": (
            "**Clause I — Centered Integer Display Equilibrium ($E(h) = m y(h) - d$, $\\sum E(h) = 0$)**\n"
            "- Raw display values $y = (y_0, \\dots, y_{m-1})$ carry an aggregate sum $d = \\sum_{h=0}^{m-1} y(h)$. Scaling by $m$ and subtracting $d$ defines the exact integer equilibrium vector:\n"
            "$$E(h) = m y(h) - d, \\qquad \\sum_{h=0}^{m-1} E(h) = m\\sum_{h=0}^{m-1} y(h) - m d = 0, \\qquad E(h) \\equiv -d \\pmod m, \\qquad y(h) = \\frac{E(h) + d}{m}.$$\n"
            "Every component $E(h)$ measures exact integer deviation from the row mean while preserving $-d \\bmod m$ in its modular residue.\n"
            "- In a 9-slot centered frame (`N = 9`, center index `s = 4`, `L = R = 4`), leaving the center position unfilled keeps the 8 surrounding displacements $\\delta \\in \\{-4,-3,-2,-1,1,2,3,4\\}$ under a fixed-point-free opposite-contact involution $o(\\delta) = -\\delta$.\n\n"
            "**Clause II — Mutually Constraining Observation Families Without External Container Walls**\n"
            "- Instead of imposing an arbitrary ambient bounding box, for observation families $O_i : K \\to Y_i$ with images $I_i = \\mathrm{im}(O_i)$, the marginal product grid is $U(R) = \\prod_i I_i$, the attained equilibrium compatibility locus is $\\operatorname{Eqp}_{(O,E)} = \\{x \\in K : (O_i(x))_{i \\in I} \\in E_D\\}$ (`A(R)`), and the forbidden combinations form $N(R) = U(R) \\setminus A(R)$.\n"
            "- Each subsystem $X_A$ is bounded solely by the participating companion subsystems $X_B$ via witnessed joint tuples. Pairwise projections alone on a 4-bit space preserve only $\\binom{4}{2} = 6$ two-coordinate constraints and miss higher-order multi-way constraints; retaining multi-way witnesses preserves the full structure.\n\n"
            "**Clause III — Decomposition Through Relative Motion & Conserved Cahn–Hilliard Curvature Cancellation**\n"
            "- **Relative Motion Decomposition**: When a state $x = a + m q + r$ shifts by $D = x' - x$ while its relative origin $a$ shifts by $h = a' - a$, the relative displacement $D - h$ splits cleanly into discrete quotient steps $\\kappa = q' - q$ and intra-cell remainder shift $r' - r$:\n"
            "$$D - h = m(q' - q) + (r' - r), \\qquad q' - q = \\left\\lfloor \\frac{r + D - h}{m} \\right\\rfloor = \\kappa, \\qquad r' = (r + D - h) \\bmod m.$$\n"
            "Co-moving shifts ($D = h$) keep $\\kappa = 0$ and $r' = r$; relative motion ($D \\ne h$) generates discrete carry jumps $\\kappa$ and phase shifts $r' - r$. Similarly, cut motion yields $D(h) - D(h-1) = 2\\nu_{m-h}$, coupled parameter/state motion yields $\\Delta F = C\\Delta E + E\\Delta C + \\Delta C\\Delta E - \\Delta S$, and skew-symmetric quadratic advection $N_i(a) = -\\sum_{j,k} C_{ijk} a_j a_k$ ($C_{ijk} = -C_{kji}$) satisfies $a \\cdot N(a) = 0$ (conserving quadratic energy while redistributing mode covariance).\n"
            "- **Discrete & Continuous Spinodal Precipitation**: On finite domains, adjoining a new observation $J \\to J'$ precipitates candidates with disagreements in $J' \\setminus J$ out of the look-alike shell $H(x; J) \\setminus H(\\Omega; x)$ into excluded states via $\\Delta E(x; J) = -\\Delta U(x; J)$. On a weighted graph with incidence matrix $B$ ($\\mathbf{1}^T B = 0$) and Laplacian $L = B\\,\\mathrm{diag}(w_e) B^T$, the conserved Cahn–Hilliard / regular-solution flow\n"
            "$$\\Psi(c) = \\sum_{i=1}^n \\Bigl[\\theta\\bigl(c_i \\log c_i + (1-c_i)\\log(1-c_i)\\bigr) + c_i(1-c_i)\\Bigr] + \\frac{\\kappa}{2}\\,c^T L c, \\qquad c_t = -\\gamma L \\nabla\\Psi(c)$$\n"
            "conserves total mass ($\\mathbf{1}^T c_t = 0$) and linearizes around uniform equilibrium $c_0$ on eigenmode $L v_\\lambda = \\lambda v_\\lambda$ ($\\lambda > 0$) with mode curvature $a_\\lambda = \\frac{\\theta}{c_0(1-c_0)} - 2 + \\kappa\\lambda$: unstable modes ($a_\\lambda < 0$) spontaneously phase-separate, while stable modes ($a_\\lambda > 0$) have relaxation times $\\tau_{\\mathrm{amp}}(\\lambda) = \\frac{1}{\\gamma \\lambda a_\\lambda} = 2\\tau_{\\mathrm{var}}(\\lambda)$ and stationary thermal variance $V_{\\mathrm{stat}}(\\lambda) = \\frac{\\theta}{a_\\lambda}$ whose ratio **cancels free-energy curvature $a_\\lambda$ identically**:\n"
            "$$\\frac{V_{\\mathrm{stat}}(\\lambda)}{\\tau_{\\mathrm{amp}}(\\lambda)} = \\gamma\\,\\theta\\,\\lambda.$$\n\n"
            "**Clause IV — `{3, 6, 9}` Layer-Break Cuts (`1/3, 2/3, 1`) Interlocking `[10, 6, 4]`, `[8, 4, 4]`, and `[7, 4, 3]`**\n"
            "- For any base $B \\ge m \\ge 2$ with gap count $s = B - m = 3$ and $B \\equiv 1 \\pmod 3$, the floor embedding $Q_{B,m}(w) = \\lfloor B w / m \\rfloor$ omits the three ceiling cuts $\\lceil B j / 3 \\rceil - 1 = \\frac{B-1}{3}, \\frac{2(B-1)}{3}, B-1$ ($j = 1,2,3$) at normalized positions **`1/3, 2/3, 1`**. At $(B, m) = (10, 7)$, these evaluate to `{3, 6, 9}`, splitting $V = \\{0, 1, 2, 4, 5, 7, 8\\}$ into `[0, 1, 2]` ($\\beta=0$), `[4, 5]` ($\\beta=+1$), and `[7, 8]` ($\\beta=+2$) with gap indicator $z = (0,0,1,0,1,0,1)$ active at 1-based seats `{3, 5, 7}`.\n"
            "- The three codes form the exact nested tower:\n"
            "  - **`[7, 4, 3]`**: Length `7` ($|V| = 7$ attained slots after puncturing `{3, 6, 9}`), dimension `4`, minimum distance `3` (weight-3 Fano lines), `3` parity checks.\n"
            "  - **`[8, 4, 4]`**: Extended 8-slot even-parity zero-moment code (`n = 8, k = 4, d = 4, 4 parity checks`), closed under the order-6 binary action $T$ ($T^6 = I$) whose nilpotent residual $N = T^3 + I$ cycles through `(9, 15, 6, 9, 15, 6)` with $\\mathrm{im}\\,N = \\ker N = \\{0, 6, 9, 15\\}$.\n"
            "  - **`[10, 6, 4]`**: Full 10-slot decimal code (`n = 10` = `7` attained slots $\\sqcup$ `3` cuts `{3, 6, 9}`, dimension `k = 6` matching the 6-digit period-6 reptend `142857`, minimum distance `d = 4`, preserving all `4` parity checks of `[8,4,4]`): $[7,4,3] \\xrightarrow{(+1,0,+1)} [8,4,4] \\xrightarrow{(+2,+2,0)} [10,6,4]$."
        ),
        "exaptation_to_siblings": (
            "1. **Co-Presence With `DIGIT-3`, `DIGIT-6`, `DIGIT-9`, `OP-COMMA`, and `OP-PAREN`**: Defines the three normalized wall-cut positions `{3, 6, 9}` (`1/3, 2/3, 1`) and gap indicator `(0,0,1,0,1,0,1)` separating the three `[10,6,4]` intervals `[0, 1, 2]`, `[4, 5]`, `[7, 8]`.\n"
            "2. **Co-Presence With `LAT-P` & `RESIDUAL`**: Displacing an `[8,4,4]` codeword $C_r$ yields the pinned `[7,4,3]` puncture residual $\\nabla_r f = (1+S)e_r + e_{r+s}$ and exact coboundary identity `old['residual'] ^ change['residual'] ^ section_sum['residual']`.\n"
            "3. **Co-Presence With `OP-EQUAL` (`=`), `OP-COLON` (`:`), and `LAT-B`**: Defines the joint zero-disagreement horizon $H(\\Omega; x)$, the balanced cut $D(h) = 0$ across `OP-COLON`, and the zero-sum storage invariant $y_0 + y_1 + y_2 = 0$ in `passive_storage_balance` ($|K|=25$)."
        ),
        "selective_null": (
            "(1) **Orbit-Sum and Fluctuation Projectors (`rank A = 3, rank B = 6, A B = 0`)**: On the 9-element contact table `{6,9,15} x {6,9,15}`, $A = I + P + P^2$ (`rank 3`) and $B = 3I - A$ (`rank 6`) satisfy $A B = 0$, annihilating each other's images (`rank A + rank B = 9`); "
            "(2) **Centered Display Projector**: $C_{\\mathrm{eq}} = m I_m - \\mathbf{1}_m \\mathbf{1}_m^T$ ($E = C_{\\mathrm{eq}} y$) satisfies $C_{\\mathrm{eq}}^2 = m C_{\\mathrm{eq}}$ and annihilates uniform shifts $\\mathrm{span}(\\mathbf{1}_m)$, with $y = (E + d\\mathbf{1}_m)/m$ restored by adjoining $d = \\mathbf{1}_m^T y$; "
            "(3) **Conserved Graph Laplacian Projector**: $L = B W B^T$ satisfies $L \\mathbf{1}_n = 0$, annihilating uniform chemical-potential shifts while conserving $\\mathbf{1}_n^T c$; "
            "(4) **Domain Equilibria (`|K|=25`)**: In `passive_storage_balance`, `(q^2 + p^2)/2` has $|H(p)| \\in [1, 8], U \\in [0, 7], M = 24, |N(R)| = 125$, and in `linear_elimination`, `y_0 + y_1` has $|H(p)| \\in [1, 5], U \\in [0, 4], M = 24, |N(R)| = 200$; adjoining Observation 2 resolves both to $U = 0$."
        ),
        "countercorollary_law": (
            "1. **`{3, 6, 9}` 7-Bit Complements & `10 = 7 + 3` Deck Determinant Identity**: In 7-bit ASCII, `'3'` (`0x33 = 51`), `'6'` (`0x36 = 54`), and `'9'` (`0x39 = 57`) flip under `0x7F ^ c` onto `'L'` (`76`), `'I'` (`73`), and `'F'` (`70`), while on the $10 \\times 10$ circulant deck, the 7-slot attained incidence matrix $X$ ($\\det X = +7$) and 3-cut complement matrix $Y = J - X$ ($\\det Y = -3$) satisfy $X X^T - 4J = Y Y^T$ and $Y^{-1} = -X^{-1} + J/21$.\n"
            "2. **Delimiter Complements**: `','` (`0x2C = 44`) flips under `0x7F ^ c` onto `'S'` (`0x53 = 83`), `'['` (`91`) onto `'$'` (`36`), and `']'` (`93`) onto `'\"'` (`34`).\n"
            "3. **Codeword & Equality Mirrors**: `'E'` (`69`) and `':'` (`58`) are both cyclic `[7,4,3]` codewords (`69 ^ 58 = 127`); `'=' ^ 'B' = 0x7F` (`61 + 66 = 127`); and `'P' ^ '/' = 0x7F` (`80 + 47 = 127`).\n"
            "4. **Alias-to-Exclusion Conservation**: Across every domain $K$, normalized unresolved aliases and excluded states satisfy $\\frac{U(x; J)}{M(x)} + \\frac{E(x; J)}{M(x)} = 1$ and $D(J; x) - D_{\\text{full}}(x) = 2\\,U(x; J)$."
        ),
        "are_oeis": "Signed balance profile $D(h)$ (`0` at equilibrium), extended `[8,4,4]` & `[7,4,3]` Hamming weight enumerators, multiples of three $3n$ (`{3, 6, 9, ...}` layer cuts), cyclic period-6 reptend digits of $1/7 = 0.\\overline{142857}$, and unit conservation sequence $1, 1, 1, \\dots$",
        "not_oeis": "Integers coprime to $3$ ($1, 2, 4, 5, 7, 8, \\dots$ — the 7 attained `[7,4,3]` positions $V$ between `{3, 6, 9}`), non-zero remainder displacement $r' - r$ under moving bound, and nonlinear Boolean function count $2^{2^n} - 2^{n+1}$",
        "bespoke_sections_fn": _bespoke_concept_equipoise_sections,
        "sec4_heading_body": "Ambiguity Resolution, Null-Place Structure & Boundary Conditions",
        "sec5_heading_body": "Related Dossiers, Sequence Bridges & Self-Check Verification",
        "extra_nonclosure_note": (
            "Across all $2^L$ parity runs of length $L$, lever masses sum to zero ($\\sum_v \\mu(v) = 4^L - (1+3)^L = 0$) while net torque is strictly positive ($\\sum_v C(v) = L \\cdot 4^{L-1} > 0$). "
            "Scale-symmetric floor differences $\\Delta = \\lfloor \\mu x_0/W\\rfloor - \\lfloor C/W\\rfloor = \\lfloor \\mu x_L/M\\rfloor - \\lfloor C/M\\rfloor$, dual-face conservation $\\Delta + \\bar{\\Delta} = \\mu$ ($\\bar{\\Delta} > 0$ for $\\mu > 0$), "
            "Whole/Sub return $3\\Delta_r = 3\\Delta_s - (u_s+1) + \\xi\\mu_r$, calibrated $H$-field convolutions $\\mathrm{bits}(u)_k \\oplus r_k \\oplus \\delta_k = 0$, the lifted 5-tuple nines-complement involution "
            "$J(S, U, A, c, z) = (\\Omega\\setminus S, 27-U, 9-A, 2-c, 1-z)$, **Asymmetric Operator Equipoise** ($L_{\\mathrm{att}} = G + B_{\\mathrm{esc}}$ vs. $L_{\\mathrm{can}} = G - B_{\\mathrm{esc}}$ having unequal opposed boundary faces $\\Xi_{\\mathrm{att}} \\ne \\Xi_{\\mathrm{can}}$ yet identical net displacement $L_{\\mathrm{att}}^{-1}\\Xi_{\\mathrm{att}} = L_{\\mathrm{can}}^{-1}\\Xi_{\\mathrm{can}} = W - C$), and **apposed remainders** $V(x) + V_{\\mathrm{app}}(x) = \\lfloor bx/m\\rfloor + \\lfloor((m-b)x+m-1)/m\\rfloor = x$ ($r + r_{\\mathrm{app}} = m - 1$) hold unconditionally ($\\sigma = \\tau$ verified through $\\tau \\le 17{,}087{,}914$ and cycles in $\\mathbb{Z}$ of length $\\le 6{,}820{,}118$ equal to the `5` known cycles; asymptotic closure open)."
        ),
        "extra_questions": (
            (
                "**Zero-Net-Mass Affine Run Couple & Cycle Equipoise**: Across all $2^L$ parity runs $v \\in \\{0, 1\\}^L$, why does $\\sum_v \\mu(v) = 0$ hold alongside $\\sum_v C(v) = L \\cdot 4^{L-1}$, and when does a single run achieve exact cycle equipoise $\\Delta = u - v = 0$?",
                "Summing $\\mu(v) = 2^L - 3^{\\mathrm{wt}(v)}$ over all $2^L$ binary words gives $\\sum_{k=0}^L \\binom{L}{k}(2^L - 3^k) = 4^L - (1 + 3)^L = 0$, while summing carry torques gives $\\sum_v C(v) = L \\cdot 4^{L-1}$ (for $L = 1, 2, 3, 4$: `1, 8, 48, 256`). By the Three-Rulers Identity $C = W v - M u = \\mu u - W \\Delta$, since $W = 2^L > 0$, a run achieves $\\Delta = u - v = 0$ if and only if $C = \\mu u$ (attained at `0` for $L=1$; `00, 01, 10` for $L=2$; `000` for $L=3$; and `0000, 0101, 1010` for $L=4$).",
            ),
            (
                "**Scale-Symmetric Count Form, Dual Faces & Lifted 5-Tuple Nines-Complement**: Why does $\\bar{\\Delta} > 0$ hold unconditionally whenever $\\mu > 0$, and why does nines-complement symmetry on period-6 quotients require lifting $(U, A, c)$ to a 5-tuple?",
                "Under $\\bar{u} = W - 1 - u$, $\\bar{v} = M - 1 - v$, and $Z = C + \\mu$, positive and negative faces share $\\Delta + \\bar{\\Delta} = \\mu$ with $W\\Delta = \\mu u - C$ vs. $W\\bar{\\Delta} = \\mu\\bar{u} + Z$, so $\\mu > 0$ forces $\\bar{\\Delta} > 0$ unconditionally while $\\Delta = \\lfloor\\mu x_0/W\\rfloor - \\lfloor C/W\\rfloor = \\lfloor\\mu x_L/M\\rfloor - \\lfloor C/M\\rfloor$. On the period-6 quotient deck $U_j = A_j + 10 c_j - c_{(j+1)\\bmod 6}$ ($B = 999{,}999$), naive digit reflection fails unless carries $c_j = \\frac{1}{999999}\\sum_{k=0}^5 10^{5-k}(U_{j+k} - A_{j+k})$ are reflected simultaneously via $J(S, U, A, c, z) = (\\Omega\\setminus S, 27-U, 9-A, 2-c, 1-z)$.",
            ),
            (
                "**All-Splits Return Equation, Whole/Sub Tree Step & Calibrated $H$-Field Convolutions**: How does $r = 1 s$ connect $\\Delta_r$ to $\\Delta_s$, and how do first crossings distribute across `[8,4,4]` at $m = 8$ and $m = 16$?",
                "For $r = 1 s$, $T(u_r) = u_s + W_s \\xi$ ($\\xi \\in \\{0, 1, 2\\}$) yields $3\\Delta_r = 3\\Delta_s - (u_s + 1) + \\xi\\mu_r$, while interior cuts satisfy $\\Delta_r = \\Delta_a + \\Delta_b + \\mu_a \\eta + \\mu_b \\xi$. Pointwise calibration $\\mathrm{bits}(u)_k \\oplus r_k \\oplus \\delta_k = 0$ closes $H(\\mathrm{bits}(u)) \\oplus H(r) \\oplus H(\\delta) = 0$: at $m = 8$, the `7` crossings hit nonzero 3-bit horizon addresses `1..7` once each; at $m = 16$, the `476` crossings factor at the midpoint into $6 \\mid 4$ (`12 x 23 = 276`), $7 \\mid 3$ (`6 x 30 = 180`), and $8 \\mid 2$ (`1 x 20 = 20`) via exact half-label XOR-convolutions.",
            ),
        ),
    },
)


# ============================================================================
# 3. CLEAN 5-SECTION RENDERER & ATLAS / LEDGER BUILDER
# ============================================================================

def render_operator_or_concept_dossier(
    spec: dict[str, Any],
    ax_mod,
    bit_router_mod,
    scene_cache: dict[str, dict[str, Any]],
    greek_op_cache: dict[str, dict[str, Any]],
    ten_level_mod,
    num_duel3_mod,
) -> str:
    """Render a clean 5-section first-principles dossier for an Operator, Concept, Foundational, or Presentation role."""
    role_id = spec["id"]
    sym_disp = spec["symbol_display"]
    glyphs = spec["glyphs"]
    op_name = spec["name"]
    primary_scenes = spec["primary_scenes"]

    cp_list = [ord(g[0]) for g in glyphs]
    low7_0 = cp_list[0] & 0x7F
    inv7_0 = 0x7F ^ low7_0
    inv7_ch_0 = num_duel3_mod.format_inv7_display(inv7_0)

    cp_parts = []
    for g in glyphs:
        ch = g[0]
        cp = ord(ch)
        low7 = cp & 0x7F
        inv7 = 0x7F ^ low7
        inv_ch = num_duel3_mod.format_inv7_display(inv7)
        cw7, syn7, lead7 = ax_mod.hamming7_return(low7)
        cp_parts.append(
            f"`{g}` (`U+{cp:04X}` = {cp} = `0x{cp:02X}`, 7-bit `0b{low7:07b}`, "
            f"`[7,4,3]` codeword `0x{cw7:02X}`, syndrome `{syn7}`, leader `0x{lead7:02X}`, "
            f"7-bit complement `0x7F ^ 0x{low7:02X} = 0x{inv7:02X}` = `{inv_ch}`)"
        )
    cp_str = "; ".join(cp_parts)

    def _select_sc(sref: str) -> dict[str, Any]:
        sm = scene_cache[sref]
        if sref == "interaction_constitution:alphabet_encoding_return" and sm.get("by_glyph"):
            for g in glyphs:
                if g[0] in sm["by_glyph"]:
                    m = dict(sm)
                    m.update(sm["by_glyph"][g[0]])
                    return m
                if chr(inv7_0) in sm["by_glyph"]:
                    m = dict(sm)
                    m.update(sm["by_glyph"][chr(inv7_0)])
                    return m
        return sm

    primary_sc = _select_sc(primary_scenes[0])

    scene_lines = []
    for sref in primary_scenes:
        sm = _select_sc(sref)
        att_joint = sm.get("attained_joint_count", sm.get("pr_native_count", sm["carrier_size"]))
        scene_lines.append(
            f"  - **`{sref}`** (`|K| = {sm['carrier_size']}`, attained output pairs `|A(R)| = {att_joint}`, "
            f"`unique_occurrence_by_state = {sm.get('pr_unique_occ', True)}`, "
            f"marginal grid `|U(R)| = {sm.get('distinct_primary_count', 0)} x {sm.get('distinct_further_count', 0)} = {sm.get('used_product_size', 0)}`, "
            f"**impossible joint pairs `|N(R)| = {sm.get('shared_not_maybes_count', 0)}`**): "
            f"`|H(p)| in [{sm['primary_horizon_min_max'][0]}, {sm['primary_horizon_min_max'][1]}]`, "
            f"`|H(f)| in [{sm['further_horizon_min_max'][0]}, {sm['further_horizon_min_max'][1]}]`, "
            f"`|H(Omega)| in [{sm['joint_horizon_min_max'][0]}, {sm['joint_horizon_min_max'][1]}]`, "
            f"aliases `U in [{sm['unresolved_U_primary_min_max'][0]}, {sm['unresolved_U_primary_min_max'][1]}]`, "
            f"span `M in [{sm['scene_max_M_min_max'][0]}, {sm['scene_max_M_min_max'][1]}]`, "
            f"contrast `D in [{sm['signed_contrast_D_min_max'][0]}, {sm['signed_contrast_D_min_max'][1]}]`. "
            f"Anchor `{sm['sample_anchor']}` -> `Obs 1 = {sm['sample_primary']}`, `Obs 2 = {sm['sample_further']}` "
            f"(`|H(p)|={sm['sample_H_primary']}`, `E={sm['sample_not_H_primary']}`, `|H(Omega)|={sm['sample_H_joint']}`, "
            f"`U={sm['sample_U_primary']}`, `M={sm['sample_M']}`, `D={sm['sample_D_primary']}`)."
        )

    cu_mod = num_duel3_mod._get_cu_mod()
    imp_engine_mod = num_duel3_mod._get_imp_engine_mod()
    role_4096_info = num_duel3_mod.get_role_4096_info(role_id)
    seat844_idx = num_duel3_mod._resolve_role_844_seat_idx(role_id, cp_list[0])
    seat844_p_word = f"slot-{seat844_idx:04b}"

    short_title = (
        spec["short_title"].strip()
        if spec.get("short_title")
        else imp_engine_mod.clean_balanced_short_label(op_name, 95)
    )
    short_sym = imp_engine_mod.extract_concise_symbol_badge(role_id, sym_disp, 52)
    subtitle_lines = (
        [f"> **Full Scope**: {op_name}", ""]
        if short_title != op_name
        else []
    )

    # Section 1: Overview, Intuition & Concrete Witness (supports bespoke section title)
    sec1_title = spec.get("sec1_title", "## 1. Overview, Intuition & Concrete Witness")
    sec1_lines = cu_mod.render_reader_entryway_and_microtable(
        role_id=role_id,
        sym_disp=sym_disp,
        op_name=op_name,
        primary_scene_ref=primary_scenes[0],
        primary_sc=primary_sc,
        ax_mod=ax_mod,
        role_4096_info=role_4096_info,
        low7=low7_0,
        sec1_title=sec1_title,
        concrete_picture_override=spec.get("concrete_picture"),
    )

    if role_id == "OP-STAR":
        sec1_lines.extend([
            "",
            "At zero power 27 inputs remain. Recording both scaled coordinates leaves one, two or three, depending on the reference. Even nonzero power can leave the scale ambiguous.",
            "",
            "Compare the affine and mask examples. Subtract the affine offset and rescale by `alpha^-1` to recover the stated `divmod` transport in all 1,023 cases. Multiplying the encoded values directly fails in the 880 nonzero cases. The masks `u ^ v` and `u & v` recover the product by the displayed identity, while a bit present in just one mask input can still belong to either input.",
        ])

    # Section 2: Mathematical Specification, Identity Bullets & Full Domain/Projection Structure
    sec2_title = spec.get(
        "sec2_title",
        "## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)",
    )
    sec2_card_lines = imp_engine_mod.render_implicative_kernel_card(
        role_id=role_id,
        sym_disp=sym_disp,
        op_name=op_name,
        primary_scene_ref=primary_scenes[0],
        primary_sc=primary_sc,
        low7=low7_0,
        inv7=inv7_0,
        inv7_ch=inv7_ch_0,
        seat844_idx=seat844_idx,
        seat844_p_word=seat844_p_word,
        bound_carrier=spec["bound_carrier"],
        bound_quotient=spec["bound_quotient"],
        bound_section=spec["bound_section"],
        bound_void=spec["bound_void"],
        selective_null_desc=spec["selective_null"],
        are_oeis=spec["are_oeis"],
        not_oeis=spec["not_oeis"],
        collapsible=False,
        sec2_title=sec2_title,
    )

    sec2_identity_lines = [
        f"- **Glyph Codepoints & `[7,4,3]` Decomposition**: {cp_str}",
        "",
    ]

    bound_fields = (
        ("Full Domain ($K$)", spec["bound_carrier"]),
        ("Forward Projection ($q : K \\twoheadrightarrow I_p$)", spec["bound_quotient"]),
        ("Right-Inverse Section ($s : I_p \\hookrightarrow K$)", spec["bound_section"]),
        ("Kernel Residual ($\\ker(q; s)$)", spec["bound_void"]),
    )
    domain_proj_lines: list[str] = []
    if spec.get("domain_description"):
        domain_proj_lines = ["### Domain & Projection Structure", "", spec["domain_description"], ""]
    elif any(len(v) > 420 or ("1." in v and "2." in v) for _, v in bound_fields):
        domain_proj_lines.extend(["### Domain & Projection Structure", ""])
        for label, val in bound_fields:
            domain_proj_lines.extend(_format_structured_field(label, val))
        domain_proj_lines.append("")

    # Section 3: Structural Laws, Complementary Residuals & Dualities
    sec3_title = spec.get(
        "sec3_title",
        "## 3. Scene Relations, Co-Present Coordinates & Involutions",
    )
    sec3_lines = [
        sec3_title,
        "",
        "### How This Arises Within the Joint System",
        "",
        spec["exaptation_from_whole"],
        "",
        "### Co-Present Coordinates Across the Shared Scene",
        "",
        spec["exaptation_to_siblings"],
        "",
        "### Involutions, Complements & Annihilators",
        "",
        spec["countercorollary_law"],
        "",
    ]

    # Optional Bespoke Structural Deviation Sections (allowing concept-native multi-section layouts & null-place nucleation)
    raw_bespoke = list(spec.get("bespoke_sections", ()))
    if callable(spec.get("bespoke_sections_fn")):
        raw_bespoke.extend(
            spec["bespoke_sections_fn"](ax_mod, scene_cache, greek_op_cache, num_duel3_mod)
        )
    bespoke_sec_lines: list[str] = []
    next_sec_num = 4
    for b_heading, b_body in raw_bespoke:
        bespoke_sec_lines.extend(
            [
                f"## {next_sec_num}. {b_heading}",
                "",
                b_body.strip(),
                "",
            ]
        )
        next_sec_num += 1

    sec4_heading_body = spec.get(
        "sec4_heading_body",
        "Ambiguity Resolution, Null-Place Structure & Boundary Limits",
    )
    sec4_lines = cu_mod.render_ambiguity_boundary_and_scope_section(
        role_id=role_id,
        primary_scene_ref=primary_scenes[0],
        primary_sc=primary_sc,
        scene_lines=scene_lines,
        selective_null_desc=spec["selective_null"],
        low7=low7_0,
        inv7=inv7_0,
        inv7_fmt=inv7_ch_0,
        role_4096_info=role_4096_info,
        extra_nonclosure_note=spec.get("extra_nonclosure_note", ""),
        sec4_title=f"## {next_sec_num}. {sec4_heading_body}",
    )
    next_sec_num += 1

    if role_id == "CONCEPT-H-RECONSTRUCTION-MIXED-DEFECT-AND-BOUNDARY":
        sec4_lines = [*sec4_lines, *r"""### An actual ordered-pair return, not just the two-column tally

For $0\le u,v<M$ and $2^w\ge M$, let $t_j=H(j,u)+H(j,v)$. The integer sum $S=\sum_j2^jt_j$ leaves the positions with tally one unassigned. At offset zero the signed difference is $D=-\sum_{j=1}^{M-1}\Xi(u,v,v+j)$. Hence $u=(S+D)/2$ and $v=(S-D)/2$. Check parity, range and every original tally. For example, at width two the tallies $(2,0)$ and $(0,1)$ both weigh two. With $D=0$ only the first admits $(1,1)$. For signed inputs in $[-2,2]$ shift both by two and take $M\ge5$, then undo the shift. A shorter tally or an unknown wrap requires separate evidence.

On the ten-digit circle $(0,0)$ and $(5,5)$ both have sum zero modulo ten and signed difference zero. On a connected network of $n$ unrestricted residues, compatible edge differences and a compatible modular sum with unit weights leave $\gcd(M,n)$ assignments. The [anchored-difference theorem](https://github.com/TheCosmicPattern/axioms/blob/main/axioms/residual_closure.md#retaining-differences-and-anchors-the-common-shift-residual) handles arbitrary weights and disconnected components.

### Where does the difference occur?

Keep the actual shifts, including their zeros. Write $a=\rho(u,h)$ and $b=\rho(v,h)$. Subtracting the two floor increments yields

$$\Xi(u,v,v+j)=[b\ge M-j]-[a\ge M-j].$$

At ten with offset zero, $(2,5)$ and $(3,6)$ both have sum of defects three. The first has ones at shifts 5,6,7 and the second at 4,5,6. **Their common nonzero readings at 5 and 6 leave both possibilities. The zero at 4 excludes the second.**

The second pattern also occurs for $(2,5)$ at offset one. All shifts together still allow a common translation of the inputs compensated by an opposite change in offset. Which input has remainder zero? At offset one, comparison of 2 with 0 measures $3-1=2$. Comparison with $-1$ measures $3-0=3$. In general $v=-h$ places the reference at remainder zero.

Each observed shift partitions the residue interval at $M-j$. Draw all those boundaries together. A zero requires both residues on the same side there. A positive value places $b$ above the boundary and $a$ below it, with equality on the upper side. A negative value reverses their roles. Therefore in boundary order the nonzeros must occupy one consecutive run of a single sign. Conversely the cells immediately below and above this run admit every combination in the indicated order. A gap of measured zeros inside the run or conflicting signs excludes every assignment. Unmeasured shifts impose no boundary.

If the two selected cells have lengths $r,s$, exactly $rs$ assignments remain. For all zeros the residues may share any cell, leaving the sum of squared cell lengths. No measurements leave $M^2$. Every shift measured leaves $M$ at zero and exactly one assignment otherwise. In a connected network with complete shift records a single unequal edge thus fixes its two residues, and equality edges propagate the same value. Check every other incidence for agreement. A component of equal edges alone still permits every common residue. These conclusions concern residues at the stated offset.

[Recover from tallies or from any measured shifts](../methodologies/implicative_math_engine.py) with `h_from_tallies` and `mixed_defect_cells`. The original `h_incidence_pair_reconstruction` keeps both individual columns. The new inverses receive only the stated reports.
""".splitlines(), ""]

    # Terminal Section: Related Dossiers, Sequence Bridges & Quick Verification
    if role_id.startswith("OP-"):
        atlas_val = "[`OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md`](dossier://OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](dossier://ALPHABET_DOSSIER_INDEX.md)"
    elif role_id.startswith("CONCEPT-"):
        atlas_val = "[`CONCEPTS/00_SCENE_AND_INDEX_ATLAS.md`](dossier://CONCEPTS/00_SCENE_AND_INDEX_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](dossier://ALPHABET_DOSSIER_INDEX.md)"
    elif role_id.startswith("PRES-"):
        atlas_val = "[`PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md`](dossier://PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](dossier://ALPHABET_DOSSIER_INDEX.md)"
    else:
        atlas_val = "[`ALPHABET_DOSSIER_INDEX.md`](dossier://ALPHABET_DOSSIER_INDEX.md)"

    cross_links = (
        ("Atlas & Master Index", atlas_val),
        ("Related Operators", spec["operator_atlas_ids"]),
        ("Typed Greek Operations", spec["greek_interlocks"]),
        ("Latin & Companion Roles", spec["latin_counterparts"]),
        ("Verified Equation Domains", ", ".join(f"`{s}`" for s in primary_scenes)),
    )
    sec5_heading_body = spec.get(
        "sec5_heading_body",
        "Related Dossiers, Sequence Bridges & Quick Verification",
    )
    sec5_lines = cu_mod.render_related_and_verification_section(
        role_id=role_id,
        primary_scene_ref=primary_scenes[0],
        primary_sc=primary_sc,
        low7=low7_0,
        inv7=inv7_0,
        inv7_fmt=inv7_ch_0,
        cross_links=cross_links,
        are_oeis=spec["are_oeis"],
        not_oeis=spec["not_oeis"],
        sec5_title=f"## {next_sec_num}. {sec5_heading_body}",
        extra_questions=tuple(spec.get("extra_questions", ())),
    )

    lines = [
        f"# `{role_id}` ({short_sym}) — {short_title}",
        "",
        *subtitle_lines,
        *sec1_lines,
        *sec2_card_lines,
        *sec2_identity_lines,
        *domain_proj_lines,
        *sec3_lines,
        *bespoke_sec_lines,
        *sec4_lines,
        *sec5_lines,
    ]
    return num_duel3_mod.render_scene_sections(lines, spec)


def build_operators_concepts_and_synthesis(
    dossiers_root: Path,
    ax_mod,
    bit_router_mod,
    scene_cache: dict[str, dict[str, Any]],
    greek_op_cache: dict[str, dict[str, Any]],
    ten_level_mod,
    num_duel3_mod,
) -> tuple[list[str], list[str], list[str], list[str], list[str]]:
    """Generate all 20 Symbolic Operator Dossiers in `OPERATORS/`, 22 Concept & Construct Dossiers
    in `CONCEPTS/`, 8 Foundational Dossiers, 19 Presentation Sub-Dossiers + Atlas in `PRESENTATION/`,
    12 Numeral Dossiers in `NUMERALS/`, the Operator and Concept Atlases, and
    `CROSS_DOSSIER_SYNTHESIS_AND_EVOLUTION_LEDGER.md`.
    Returns `(op_index_rows, concept_index_rows, foundational_rows, numeral_index_rows, presentation_suite_rows)`.
    """
    import presentation_and_tenet_data as pres_tenet_mod
    import implicative_math_engine

    op_dir = dossiers_root / "OPERATORS"
    concept_dir = dossiers_root / "CONCEPTS"
    r_dir = dossiers_root / "R"
    res_dir = dossiers_root / "RESIDUAL"
    underscore_dir = dossiers_root / "UNDERSCORE"
    presentation_dir = dossiers_root / "PRESENTATION"
    op_dir.mkdir(parents=True, exist_ok=True)
    concept_dir.mkdir(parents=True, exist_ok=True)
    r_dir.mkdir(parents=True, exist_ok=True)
    res_dir.mkdir(parents=True, exist_ok=True)
    underscore_dir.mkdir(parents=True, exist_ok=True)
    presentation_dir.mkdir(parents=True, exist_ok=True)

    all_op_specs = tuple(
        enrich_concept_or_operator_spec(s)
        for s in (OPERATOR_DOSSIER_SPECS + ten_level_mod.ADDITIONAL_OPERATOR_SPECS)
    )
    all_concept_specs = tuple(
        enrich_concept_or_operator_spec(s)
        for s in (CONCEPT_DOSSIER_SPECS + ten_level_mod.EMERGENT_CONSTRUCT_SPECS)
    )
    foundational_specs = ten_level_mod.FOUNDATIONAL_R_AND_RESIDUAL_SPECS

    # 1. Generate Foundational Dossiers (`R`, `RESIDUAL`, `UNDERSCORE`, `PRESENTATION`, `OFFSET`, `ORDER`, `VINCULUM`, `NOMINAL`)
    foundational_rows: list[str] = []
    for idx, fspec in enumerate(foundational_specs, 1):
        md_text = render_operator_or_concept_dossier(
            spec=fspec,
            ax_mod=ax_mod,
            bit_router_mod=bit_router_mod,
            scene_cache=scene_cache,
            greek_op_cache=greek_op_cache,
            ten_level_mod=ten_level_mod,
            num_duel3_mod=num_duel3_mod,
        )
        out_path = dossiers_root / fspec["subpath"]
        out_path.parent.mkdir(parents=True, exist_ok=True)
        num_duel3_mod.write_relativized_md(out_path, md_text, dossiers_root)
        sc0 = scene_cache[fspec["primary_scenes"][0]]
        sym_cell = implicative_math_engine.extract_concise_symbol_badge(
            fspec["id"], fspec["symbol_display"], 48
        ).replace("|", "\\|")
        name_cell = (
            fspec["short_title"].strip()
            if fspec.get("short_title")
            else implicative_math_engine.clean_balanced_short_label(fspec["name"], 115)
        ).replace("|", "\\|")
        scenes_cell = ", ".join(fspec["primary_scenes"])
        foundational_rows.append(
            f"| {idx} | [`{fspec['id']}`]({fspec['subpath']}) | {sym_cell} | "
            f"{name_cell} | `{scenes_cell}` | "
            f"$\\lvert K\\rvert={sc0['carrier_size']},\\; \\lvert H(p)\\rvert={sc0['primary_horizon_min_max']},\\; \\lvert N(R)\\rvert={sc0.get('shared_not_maybes_count', 0)}$ |"
        )

    # 1b. Generate all Presentation Sub-Dossiers (`PRES_01..PRES_19`) and Presentation Master Atlas
    presentation_suite_rows: list[str] = []
    pres_atlas_rows: list[str] = []
    for idx, pspec in enumerate(pres_tenet_mod.ALL_PRESENTATION_SUBDOSSIER_SPECS, 1):
        md_text = render_operator_or_concept_dossier(
            spec=pspec,
            ax_mod=ax_mod,
            bit_router_mod=bit_router_mod,
            scene_cache=scene_cache,
            greek_op_cache=greek_op_cache,
            ten_level_mod=ten_level_mod,
            num_duel3_mod=num_duel3_mod,
        )
        out_path = presentation_dir / pspec["filename"]
        num_duel3_mod.write_relativized_md(out_path, md_text, dossiers_root)
        sc0 = scene_cache[pspec["primary_scenes"][0]]
        sym_cell = implicative_math_engine.extract_concise_symbol_badge(
            pspec["id"], pspec["symbol_display"], 48
        ).replace("|", "\\|")
        name_cell = (
            pspec["short_title"].strip()
            if pspec.get("short_title")
            else implicative_math_engine.clean_balanced_short_label(pspec["name"], 115)
        ).replace("|", "\\|")
        scenes_cell = ", ".join(pspec["primary_scenes"])
        metrics_cell = f"$\\lvert K\\rvert={sc0['carrier_size']},\\; \\lvert H(p)\\rvert={sc0['primary_horizon_min_max']},\\; \\lvert N(R)\\rvert={sc0.get('shared_not_maybes_count', 0)}$"
        presentation_suite_rows.append(
            f"| {idx} | [`{pspec['id']}`](PRESENTATION/{pspec['filename']}) | {sym_cell} | "
            f"{name_cell} | `{scenes_cell}` | {metrics_cell} |"
        )
        pres_atlas_rows.append(
            f"| {idx} | [`{pspec['id']}`](dossier://PRESENTATION/{pspec['filename']}) | {sym_cell} | "
            f"{name_cell} | `{scenes_cell}` | {metrics_cell} |"
        )
    pres_atlas_md = pres_tenet_mod.render_presentation_master_atlas(
        pres_index_rows=pres_atlas_rows,
        scene_cache=scene_cache,
    )
    num_duel3_mod.write_relativized_md(
        presentation_dir / "00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md",
        pres_atlas_md,
        dossiers_root,
    )

    # 2. Generate all 20 Symbolic Operator Dossiers (`OP_01..OP_20`)
    op_index_rows: list[str] = []
    op_complement_rows: list[str] = []
    for idx, spec in enumerate(all_op_specs, 1):
        md_text = render_operator_or_concept_dossier(
            spec=spec,
            ax_mod=ax_mod,
            bit_router_mod=bit_router_mod,
            scene_cache=scene_cache,
            greek_op_cache=greek_op_cache,
            ten_level_mod=ten_level_mod,
            num_duel3_mod=num_duel3_mod,
        )
        out_path = op_dir / spec["filename"]
        num_duel3_mod.write_relativized_md(out_path, md_text, dossiers_root)
        sc0 = scene_cache[spec["primary_scenes"][0]]
        ch = spec["glyphs"][0][0]
        cp = ord(ch) & 0x7F
        inv = 0x7F ^ cp
        inv_disp = num_duel3_mod.format_inv7_display(inv)
        cw7, syn7, _ = ax_mod.hamming7_return(cp)
        sym_cell = implicative_math_engine.extract_concise_symbol_badge(
            spec["id"], spec["symbol_display"], 44
        ).replace("|", "\\|")
        name_cell = (
            spec["short_title"].strip()
            if spec.get("short_title")
            else implicative_math_engine.clean_balanced_short_label(spec["name"], 115)
        ).replace("|", "\\|")
        scenes_cell = ", ".join(spec["primary_scenes"])
        op_index_rows.append(
            f"| {idx} | [`{spec['id']}`](OPERATORS/{spec['filename']}) | {sym_cell} | "
            f"{name_cell} | `{scenes_cell}` | "
            f"`0x{cp:02X} ^ 0x7F = 0x{inv:02X}` ({inv_disp}) | $\\lvert K\\rvert={sc0['carrier_size']},\\; \\lvert H(p)\\rvert={sc0['primary_horizon_min_max']},\\; \\lvert N(R)\\rvert={sc0.get('shared_not_maybes_count', 0)}$ |"
        )
        op_complement_rows.append(
            f"| `{spec['id']}` | {sym_cell} | `0x{cp:02X}` ({cp}, `0b{cp:07b}`) | "
            f"`cw=0x{cw7:02X}, syn={syn7}` | `0x{inv:02X}` ({inv}, {inv_disp}) | "
            f"`{cp} + {inv} = 127`, `wt={_popcount(cp)}+{_popcount(inv)}=7` |"
        )

    # Write `OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md`
    sc_alpha = scene_cache["interaction_constitution:alphabet_encoding_return"]
    op_atlas = [
        "# Symbolic & Punctuation Operators Atlas (`)( - + * / & ^ % ! ? , : //s < > | = . ; _`)",
        "",
        "> **Location**: `OPERATORS/` · **20 Symbolic & Punctuation Dossiers**  ",
        "> Twenty roles use nineteen representative ASCII codes. Fifteen rows have uppercase complements. The other five end at `!`, `^`, `@`, ETX and space. Both slash roles have code 47. Its complement 80 cannot distinguish division from normalization.",
        "",
        "**Where does a symbol occur?** Try `python3 methodologies/implicative_math_engine.py --lookup '/'` from the repository root. Each matching role appears once. Within `//s` the slash occupies positions 0 and 1. Query `'//s'` for the whole recorded sequence. A space `' '` occurs in a presentation role; [actual spaces in a digit string can change the attainable sum](OP_20_UNDERSCORE_BLANK_AND_SUBSCRIPT_SUPERSCRIPT_DOSSIER.md#when-do-different-spacings-first-yield-the-same-sum). An empty query `''` contains no symbol. The underscore `'_'` belongs to several roles even though it also occurs in scene names. Use the role and its actual arguments to decide what applies.",
        "",
        *implicative_math_engine.render_implicative_kernel_card(
            role_id="ATLAS-OPERATORS-20",
            sym_disp="`OP_01..OP_20` (`)( - + * / & ^ % ! ? , : //s < > | = . ; _`)",
            op_name="Symbolic and Punctuation Operator Dossier Atlas",
            primary_scene_ref="interaction_constitution:alphabet_encoding_return",
            primary_sc=sc_alpha,
            low7=ord("/"),
            inv7=0x7F ^ ord("/"),
            inv7_ch="P",
            seat844_idx=5,
            seat844_p_word="slot-0101",
            bound_carrier="20 roles, 19 representative ASCII codes and `[7,4,3]` decoding of each representative",
            bound_quotient="7-bit bitwise complement involution $c \\mapsto \\mathtt{0x7F} \\oplus c$ and arithmetic-bitwise bridge $x + y = (x \\oplus y) + 2(x \\mathbin{\\&} y)$",
            bound_section="Canonical operator section $q \\circ s = \\mathrm{id}$ and `[7,4,3]` syndrome-zero core section",
            bound_void="Carry/overlap fiber $x \\mathbin{\\&} y$, Euclidean remainder $x \\bmod m$, and off-diagonal equivalence kernel $\\mathrm{Eq}(q) \\setminus \\Delta$",
            selective_null_desc="$(x + y) - (x \\oplus y) - 2(x \\mathbin{\\&} y) = 0$ and $[a < b] + [a = b] + [a > b] - 1 = 0$",
            are_oeis="Bitwise XOR $n \\oplus k$ (`^`), bitwise AND $n \\mathbin{\\&} k$ (`&`), bitwise OR $n \\mid k$ (`|`), Euclidean floor quotient $\\lfloor n/k \\rfloor$ (`//`), and remainder $n \\bmod k$ (`%`)",
            not_oeis="Zero 7-bit complement residual `(c ^ (0x7F ^ c)) ^ 0x7F = 0`",
            collapsible=True,
        ),
        "## 1. Which operation does the inscription permit?",
        "",
        "An uppercase complement requires $65 \\le 127-c \\le 90$, hence $37 \\le c \\le 62$. The table uses the first character of the first spelling in each role. A code is one observation of a role.",
        "",
        "For example, at numerator 5 and divisor 2, exact division admits 5/2 and floor division admits 2. They agree at 6 and 2. At divisor zero neither is defined here. In the ambient set of integer inputs and rational answers the complement of either graph contains every answer at divisor zero. None is thereby a quotient. An unread divisor leaves a different question about possible completions.",
        "",
        "An identification of inputs respects an operation on retained descriptions exactly when equivalent inputs have the same attainable output classes, including the empty set. Even fixed operands and fixed minus signs can admit [$2^{n-2}$ different evaluated functions as grouping changes](OP_02_MINUS_SUB_DIFF_DOSSIER.md#how-much-information-does-grouping-carry). For composition, an intermediate occurrence must fit both operations. For example, knowing only that a digit belongs to the repeating seventh hides the difference between three turns and decimal complementation. Digits 0, 3, 6 and 9 expose it. See the numeral atlas under complementary boundaries.",
        "",
        "1. **Exact 7-Bit ASCII Bitwise Complements (`0x7F ^ c`)**:",
        "   - **Six consecutive codes.** The codes 57 through 62 for `9 : ; < = >` correspond in reverse order to 70 through 65 for `F E D C B A` (Exposure E, Difference D, Container C, Balance B, Admission A). For the seven-bit checks here, 127 has syndrome zero. Linearity therefore preserves the syndrome through complementation. Both lists in the order shown have syndromes **6, 5, 4, 4, 5, 6**. None is a codeword. In contrast, `-` and `R`, `*` and `U` all have syndrome zero.",
        "   - **Radix Point & Quotient (`'.' ^ 'Q' == 0x7F`)**: `'.'` (`0x2E = 46`, separating integer from fractional tail) complements `'Q'` (`0x51 = 81`, integer floor quotient in [`Q/Q_DOSSIER.md`](dossier://Q/Q_DOSSIER.md)), with `46 + 81 = 127` and weight `4 + 3 = 7`.",
        "   - **Underscore & Space (`'_' ^ ' ' == 0x7F`)**: `'_'` (`0x5F = 95`, weight 6, decoding to codeword `0x7F`) complements ASCII Space `' '` (`0x20 = 32`, weight 1, decoding to codeword `0x00`).",
        r"   - **Where does NOT apply?** The seven-bit complements of `|` (124) and `&` (38) are ETX (3) and `Y` (89). De Morgan's law concerns the operands and result. For any finite family of bits, $1-\max_i x_i=\min_i(1-x_i)$ because the left side is one precisely when every bit is zero. For an empty family use zero for OR and one for AND. The law survives any change of spelling.",
        "   - The remaining codes appear below. The minus sign (45) and `R` (82) share the `[7,3,3]` code core. The star (42) and `U` (85) are the two alternating `[7,4,3]` codewords. The closing parenthesis (41) complements `V` (86).",
        "",
        "2. **Exact Arithmetic–Bitwise–Order Bridge, 16-Op Prefix-Carry Unification & Affine Record Transport**:",
        "   $$x + y = (x \\oplus y) + 2(x \\mathbin{\\&} y) = (x \\mathbin{|} y) + (x \\mathbin{\\&} y), \\qquad P(x) P(y) = P(x \\oplus y)\\,P(x \\mathbin{\\&} y)^2, \\qquad [a < b] + [a = b] + [a > b] = 1.$$",
        "   - **16-Operation Prefix-Carry Unification (`CROSS(Lp, Lg, Lc, Ln)`)**: Propagating parallel carry $C$ from $(P, G) = (a \\oplus b,\\, a \\mathbin{\\&} b)$ **first** (`evaluation order`) unifies all Boolean gates with modular `ADD` (`(M, 0, M, 0)`) and ones'-complement `SUB` (`~CROSS(M, 0, M, 0; ~a, b)`), while ordered-pair recovery from $(u \\mathbin{\\&} v,\\, u \\oplus v)$ needs **only** $\\mathrm{wt}(u \\oplus v)$ orientation bits (`minimal interface`).",
        "   - **Affine Record Transport (`880 / 1,023`) & Cyclotomic Overlap (`7,680` Pairs)**: Centering/rescaling affine records $R(x) = \\alpha x + \\beta$ **first** before multiplying prevents the `880 / 1,023` nonzero-pair product failure across `(3,2)..(19,21)`, and $P(u)P(v) = P(u \\oplus v)P(u \\mathbin{\\&} v)^2$ holds across all `7,680` cyclotomic pairs ($b = 2..31$).",
        "",
        "## 2. Seven-bit complements of representative codes",
        "",
        "| Role ID | Spelling | Representative ASCII code | `[7,4,3]` Decoding | 7-Bit Complement `0x7F ^ c` | Sum & Weight Conservation |",
        "|---|---|---|---|---|---|",
        *op_complement_rows,
        "",
        "## 3. Master Navigation Table of the 20 Symbolic Operator Dossiers",
        "",
        "| # | Role ID & Dossier Link | Symbol | Operational Name | Primary Verified Domains | 7-Bit Complement (`0x7F ^ c`) | Domain & Impossible-Pair Metrics |",
        "|---:|---|---|---|---|---|---|",
        *op_index_rows,
        "",
    ]
    num_duel3_mod.write_relativized_md(
        op_dir / "00_OPERATOR_SYMBOLOGY_ATLAS.md",
        "\n".join(op_atlas),
        dossiers_root,
    )

    # 3. Generate all 22 Concept & Construct Dossiers
    concept_index_rows: list[str] = []
    for idx, spec in enumerate(all_concept_specs, 1):
        md_text = render_operator_or_concept_dossier(
            spec=spec,
            ax_mod=ax_mod,
            bit_router_mod=bit_router_mod,
            scene_cache=scene_cache,
            greek_op_cache=greek_op_cache,
            ten_level_mod=ten_level_mod,
            num_duel3_mod=num_duel3_mod,
        )
        out_path = concept_dir / spec["filename"]
        num_duel3_mod.write_relativized_md(out_path, md_text, dossiers_root)
        sc0 = scene_cache[spec["primary_scenes"][0]]
        sym_cell = implicative_math_engine.extract_concise_symbol_badge(
            spec["id"], spec["symbol_display"], 48
        ).replace("|", "\\|")
        name_cell = (
            spec["short_title"].strip()
            if spec.get("short_title")
            else implicative_math_engine.clean_balanced_short_label(spec["name"], 115)
        ).replace("|", "\\|")
        scenes_cell = ", ".join(spec["primary_scenes"])
        concept_index_rows.append(
            f"| {idx} | [`{spec['id']}`](CONCEPTS/{spec['filename']}) | {sym_cell} | "
            f"{name_cell} | `{scenes_cell}` | $\\lvert K\\rvert={sc0['carrier_size']},\\; \\lvert H(p)\\rvert={sc0['primary_horizon_min_max']},\\; \\lvert N(R)\\rvert={sc0.get('shared_not_maybes_count', 0)}$ |"
        )

    import role_coordinates_and_null_places as rcnp_mod

    # Live-compute the 5-Archetype Scene Partition (1 + 1 + 4 + 16 + 11 = 33) and 4-Regime Greek Partition (4 + 2 + 8 + 7 = 21)
    arch_id_to_roman = {
        "I_NULL_BOUNDARY_EXCLUSION": "I",
        "II_NULL_FORBIDDEN_PAIRS_FREE_PRODUCT": "II",
        "III_UNIFORM_FIBER_BUNDLE": "III",
        "IV_MIXED_RANK_DROP_STRATUM": "IV",
        "V_INTRINSIC_GAUGE_NULLSPACE": "V",
    }
    arch_members: dict[str, list[str]] = {k: [] for k in ("I", "II", "III", "IV", "V")}
    scene_atlas_rows = []
    for idx, sref in enumerate(ax_mod.ALPHABET_SCENE_REFS, 1):
        sm = scene_cache[sref]
        arch_info = rcnp_mod.classify_scene_null_archetype(sm)
        arch_code = arch_id_to_roman[arch_info["archetype_id"]]
        arch_members[arch_code].append(sref)
        roles_here = [r[0] for r in ax_mod.ALPHABET_ROLE_RECORDS if sref in r[4]]
        roles_str = ", ".join(roles_here)
        scene_atlas_rows.append(
            f"| {idx} | `{sref}` | **`{arch_code}`** | `{sm['carrier_size']}` | `{roles_str}` | "
            f"`{sm['primary_horizon_min_max']}` | `{sm['further_horizon_min_max']}` | `{sm['joint_horizon_min_max']}` | "
            f"`{sm['unresolved_U_primary_min_max']}` | `{sm['scene_max_M_min_max']}` | `{sm['signed_contrast_D_min_max']}` | "
            f"$\\lvert U(R)\\rvert={sm['used_product_size']}$ (`{sm['distinct_primary_count']}x{sm['distinct_further_count']}`), $\\lvert A(R)\\rvert={sm['attained_joint_count']}$, $\\lvert N(R)\\rvert={sm['shared_not_maybes_count']}$ |"
        )
    arch_counts = {k: len(v) for k, v in arch_members.items()}
    assert (arch_counts["I"], arch_counts["II"], arch_counts["III"], arch_counts["IV"], arch_counts["V"]) == (1, 1, 4, 16, 11)

    greek_reg_members: dict[str, list[str]] = {"G1": [], "G2": [], "G3": [], "G4": []}
    greek_id_to_code = {
        "G1_INJECTIVE_NULL_ALIAS_EMBEDDING": "G1",
        "G2_EXACT_DIRECT_PRODUCT_DECOMPOSITION": "G2",
        "G3_SINGLETON_JOINT_QUOTIENT": "G3",
        "G4_NON_SINGLETON_GAUGE_FIBER": "G4",
    }
    for gop in ax_mod.GREEK_OPERATOR_NAMES:
        gid = rcnp_mod.classify_greek_op_null_regime(greek_op_cache[gop])["regime_id"]
        greek_reg_members[greek_id_to_code[gid]].append(gop)
    assert [len(greek_reg_members[k]) for k in ("G1", "G2", "G3", "G4")] == [4, 2, 8, 7]
    g1_list_s = ", ".join(f"`{x}`" for x in greek_reg_members["G1"])
    g2_list_s = ", ".join(f"`{x}`" for x in greek_reg_members["G2"])
    g3_list_s = ", ".join(f"`{x}`" for x in greek_reg_members["G3"])
    g4_list_s = ", ".join(f"`{x}`" for x in greek_reg_members["G4"])

    concept_atlas = [
        "# Shared Mathematical Concepts, Twelve-Pillar Continuum & 33 Verified Equation Domains Atlas",
        "",
        "> **Location**: `CONCEPTS/` · **22 Standalone Concept Dossiers + 33 Verified Equation Domains (`1 + 1 + 4 + 16 + 11 = 33`)**  ",
        "> **Scope**: Unifies the **12-Pillar Parameter-Free Continuum Synthesis** (`CONCEPT-GENERAL-CONTINUATION`, spanning unbounded Euclidean domains, 5-field semigroups & sequence-valued finite fields, Schreier/Duhamel cocycles, Bockstein $p$-torsion, $PG(r-1,q)$, centered Dirichlet Green's unit-trace inverse & dynamic Schur memory, de Boor divided differences, `2`-adic Complement-Transfer / Six-Way Single-Scene Collapse / All-Splits Seam Carries / Laws 9–11 & Denjoy–Koksma certificate, Non-Von-Neumann `1.000x` `[8,4,4]` streams & table-free $\\mathrm{GF}(8)$ dual-moment ALUs, dispersive-gravitational/2-jet/rectangular-BBP/SI/Bose–Fermi QEC, sparse cographic cut-distance / polarized Horn / Golay `[24,12,8]`, and Dedekind–Kummer prime-ideal splitting / Euler-mass peeling / torus lenses) with finite test specimens (`CONCEPT-4096-COMPLETION`), the **Five-Archetype Null-Place Scene Partition** (`CONCEPT-SCENE`), four international technical standards (`ISO/IEC 40314 MathML`, `ISO 80000-2`, `ISO/IEC 19775 X3D`, `ISO 10303 STEP`), and projection-residual cocycle tomography (`PRCT`).",
        "",
        *implicative_math_engine.render_implicative_kernel_card(
            role_id="ATLAS-CONCEPTS-AND-33-SCENES",
            sym_disp="`CONCEPTS/00_SCENE_AND_INDEX_ATLAS` (22 Concept Dossiers & 33 Equation Domains)",
            op_name="Shared Concepts, Twelve-Pillar Mathematical Continuation, Null-Place Partitions and 33 Equation Domains Atlas",
            primary_scene_ref="interaction_constitution:linear_elimination",
            primary_sc=scene_cache["interaction_constitution:linear_elimination"],
            low7=ord("S"),
            inv7=0x7F ^ ord("S"),
            inv7_ch=",",
            seat844_idx=6,
            seat844_p_word="slot-0110",
            bound_carrier="22 Concept dossiers, 12 parameter-free continuum pillars, and all 33 verified finite equation domains (`1 + 1 + 4 + 16 + 11 = 33`)",
            bound_quotient="$O(J; -) : K \\twoheadrightarrow A(J)$ across $J \\subseteq \\Omega$, two-column reconstruction $H^T = Q K = S D K$, and 4-point mixed defect $\\Xi(u,v,w)$",
            bound_section="Unit-span section $\\Phi(m; u)$, anchor section $y|_J$, `2`-adic complement-transfer $n(z) = -1 - z$, and `[8,4,4]`/`[7,4,3]` pinned code section",
            bound_void="Impossible joint output pairs $N(R) = (I_1 \\times I_2) \\setminus A(R)$, look-alike ambiguity $U(x; J)$, and retained nullity $\\mathrm{rank}(B) - \\mathrm{rank}(B|_J)$",
            selective_null_desc="$C \\cdot E = 0$, $\\sum_{h=1}^m \\Gamma(m; u, v, h) = 0$, $\\sum_{v \\in \\{0,1\\}^L} \\mu(v) = 0$, and $I - I^T = 0$",
            are_oeis="Signed cut-balance sequence $a(n) = D(\\nu; h)$, Euclidean quotient staircase $\\lfloor n/k \\rfloor$, divisibility incidence $[k \\mid n]$, dyadic slice start $s \\cdot 2^{s-1}$ and length $(s+2)2^{s-1}$, even-row covers $W(2,n,2)$, and carry cocycle $\\Gamma(m; u, v)$",
            not_oeis="Zero-defect conservation identities ($C \\cdot E = 0$, $\\sum \\mu(v) = 0$, and $I - I^T = 0$)",
            collapsible=True,
        ),
        "## 1. Master Navigation Table of the 22 Concept Dossiers",
        "",
        "| # | Concept ID & Dossier Link | Symbol / Notation | Title & Core Law | Primary Anchor Domains | Domain & Impossible-Pair Metrics |",
        "|---:|---|---|---|---|---|",
        *concept_index_rows,
        "",
        "## 2. How the 22 Concept Dossiers Connect Standard Mathematics & Finite Specimens",
        "- **Twelve-Pillar Parameter-Free Continuation ([`CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md`](dossier://CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md) & [`methodologies/general_mathematics_continuum.py`](dossier://methodologies/general_mathematics_continuum.py))**: Unifies all **12 parameter-free continuum pillars**—lifting finite specimens into unbounded Euclidean domains ($\\mathbb{Z}, \\mathbb{Q}[x]$), arbitrary-$(m,b)$ Sylvester semigroups & monotone-mask Fourier ranks, sectioned-epimorphism cohomology & noncommutative Duhamel zippers $R_{u \\gg v}$, Bockstein integral saturation ($k \\le v_p(W)$) & general projective spaces $PG(r-1,q)$, centered discrete Dirichlet Green's unit-trace inverse $\\operatorname{tr}(T_+(s)^{-1}) = 1$ & `77 / 140 / 168` free-vs.-conserved port-uniform arbitrage, de Boor divided differences $D_r f$, odd-prime character sign law $\\chi(ab^j)=\\chi(a)(-1)^{Hj}$ & Cahn–Hilliard fluctuation cancellation, multiply-free $\\mathrm{GF}(2^3)$ hardware contraction, disagreement-signature tomography, **Pillar 8** (`2`-adic Complement-Transfer $n(z) = -1 - z$, Zero-Net-Mass Affine Run Couple $\\sum_v \\mu(v) = 0$, complement-product contraction $M(r)M(\\bar{r})=3^L<4^L$, all-length $k=1,2$ analytic cycle exclusions, six-way single-scene equipoise collapse, All-Splits Seam-Carry Return $\\Delta_r = \\Delta_a + \\Delta_b + \\mu_a \\eta + \\mu_b \\xi$, Law 10 `+27/-5` carry-tower fault & Law 11 `3x+q` zero-winding falsifiers, Four-Way Pinch, 47-odd-run lower bound, conditional `17,087,914` pos / `10,444,046` Denjoy–Koksma neg certificates, and `[8,4,4]` Ternary Coset Sums), **Pillar 9** (`1.000x` `[8,4,4]` `EpochInverse` stream transducers, `4096` borrow 2-cocycle hinge partition, table-free $\\mathrm{GF}(8)\\times\\mathrm{GF}(8)$ dual-moment 256-byte bijection & zero-loop popcount, chiral coset multipliers, clockless retiming, and `(7, 93, 120)` sphere packing), **Pillar 10** (Voyager `16.022 h` endpoint-support split & dispersive-gravitational $(\\partial_\\omega - \\omega^{-1})$ column separation, curved-chart 2-jet acceleration inversion $a = J^{-1}(b - K[J^{-1}w, J^{-1}w])$ & two-plane lens curl $A - A^T = b[U_2, U_1]$, rectangular Casorati BBP spike decomposition, 7-axis SI $\\hbar$-elimination, and thermal Bose–Fermi stabilizer syndrome equivalence $\\Pr_B(Hn\\equiv s) = \\Pr_F(H\\varepsilon\\equiv s)$), **Pillar 11** (sparse cographic $\\lambda(G)$ fault repair, Cayley $\\mathrm{SO}(3,\\mathbb{Q})$ holonomy, complement-polarized Horn closure, $\\mathrm{PGL}_2(\\mathbb{Q})$ Möbius cross-ratio, and Chiral Turyn Golay `[24,12,8]`), and **Pillar 12** (Dedekind–Kummer `PrimeIdeal` splitting & Dedekind's 1878 essential index divisor $p=2$, cyclotomic valuations & Zsigmondy exceptions, unique top-prime peeling of Euler's reciprocal mass $M(S) = \\prod \\frac{p}{p-1}$, universal unit-order census $T(n,k)$, Cornacchia $169x^2+9y^2=p$ torus lenses, and parity rank stratification + $p=17$ cross-polytope sphere alignment).",
        "- **`SCENE` ([`CONCEPTS/SCENE_DOSSIER.md`](dossier://CONCEPTS/SCENE_DOSSIER.md))**: Partitions all `33` scenes into **Five Null-Place Archetypes** (`1 + 1 + 4 + 16 + 11 = 33`), classifies all `21` typed Greek operations into **Four Null-Place Regimes** (`4 + 2 + 8 + 7 = 21`), and distinguishes **five exact negation/complement operations** (`0x7F ^ c`, `(2^w-1) ^ x`, `K \\ H(x; J)`, `N(R) = (I_1 x I_2) \\ A(R)`, and floor/ceiling swap $\\lfloor x \\rfloor + (-\\lfloor -x \\rfloor)$).",
        "- **`INDEX` ([`CONCEPTS/INDEX_DOSSIER.md`](dossier://CONCEPTS/INDEX_DOSSIER.md))**: Unifies five indexing mechanisms—domain-span normalization $M(x)$, bijective combinadic coding `encode(nu, h) <-> decode(j)` with $D(h) = s+k-2b_{k-h}-2h$, positional gap-shift $V(m, B; x) = x + \\beta(m, B; x)$, 16-place hex slot separation at position 15 (`'0'` vs `'G'`), and the least-base prime-reptend sequence $a(n) = 2, 3, 10, 6, 15, 91, \\dots$.",
        "- **`EQUIPOISE` ([`CONCEPTS/EQUIPOISE_DOSSIER.md`](dossier://CONCEPTS/EQUIPOISE_DOSSIER.md))**: Unifies `{3, 6, 9}` layer-break cuts (`1/3, 2/3, 1`) across `[10, 6, 4]` $\\leftrightarrow$ `[8, 4, 4]` $\\leftrightarrow$ `[7, 4, 3]`, centered display $E(h) = m y(h) - d$, 9-slot opposite-contact involution, mutually constraining $\\operatorname{Eqp}_{(O,E)}$, joint horizon $H(\\Omega; x)$, `[8,4,4]`/`[7,4,3]` puncture splitting, relative motion & Cahn–Hilliard curvature cancellation ($V_{\\mathrm{stat}}(\\lambda)/\\tau_{\\mathrm{amp}}(\\lambda) = \\gamma\\theta\\lambda$), Zero-Net-Mass Affine Run Couple & All-Splits Return, scale-symmetric count form $\\Delta = \\lfloor\\mu x_0/W\\rfloor - \\lfloor C/W\\rfloor = \\lfloor\\mu x_L/M\\rfloor - \\lfloor C/M\\rfloor$, dual-face conservation $\\Delta + \\bar{\\Delta} = \\mu$ ($\\bar{\\Delta} > 0$ for $\\mu > 0$), dual bend ratios $(P, \\bar{P})$, negative staircase bound, $(a+2)k^2 > 2x_0$, Whole/Sub return $3\\Delta_r = 3\\Delta_s - (u_s+1) + \\xi\\mu_r$, calibrated $H$-field convolutions (`m = 8` `1..7`, `m = 16` `276+180+20=476`), and lifted 5-tuple nines-complement involution (`999,999` carry inverse) & Markov flux split.",
        "- **`LOG` ([`CONCEPTS/LOG_DOSSIER.md`](dossier://CONCEPTS/LOG_DOSSIER.md))**: Separates continuous/rational logarithm ($A\\log q = \\log C$), modular discrete logarithm `ind`, $p$-adic prime valuation $v_p$, and $\\ell = \\ln 2$, and establishes the 7-axis SI dimensional lattice `(s, m, kg, A, K, mol, cd)` with unimodular Planck-constant elimination $15\\sigma_{\\mathrm{SB}} e^4 m_{\\mathrm{e}} c = 16\\pi^5 k_{\\mathrm{B}}^4 \\varepsilon_0^2 R_\\infty$.",
        "- **`PI` ([`CONCEPTS/PI_DOSSIER.md`](dossier://CONCEPTS/PI_DOSSIER.md))**: Disambiguates four distinct constructs often overloaded onto $\\pi$: sub-family projection $O(S; -)$, subset product $\\Pi_{\\text{prod}}$, prime-counting step function $\\mathrm{PrimeCount}(x)$, and the circle constant $\\pi$ (plus the Greek Unicode XOR carry jump at `U+03A0`).",
        "- **`GF` ([`CONCEPTS/GF_DOSSIER.md`](dossier://CONCEPTS/GF_DOSSIER.md))**: Separates Galois fields $\\mathrm{GF}(p^k)$ and $\\mathrm{GF}(8)$ trace polynomials ($f(x) = c \\oplus \\mathrm{Tr}(ax \\oplus bx^3) \\oplus p[x=0]$), generating functions $H_{LM}(z) = H_L(z)H_M(z^L)$, and Fermi's coupling constant $G_F$.",
        "- **`EXP / ZETA / MU` ([`CONCEPTS/EXP_ZETA_MOBIUS_DOSSIER.md`](dossier://CONCEPTS/EXP_ZETA_MOBIUS_DOSSIER.md))**: Connects matrix exponential propagators $\\exp(tA)$ and flat smooth functions $\\exp(-1/t^2)$ with poset zeta cumulation $y = Pf$ and exact Möbius inversion $f = P^{-1}y$.",
        "- **`FOURIER / WALSH / TRIG` ([`CONCEPTS/FOURIER_WALSH_TRIG_DOSSIER.md`](dossier://CONCEPTS/FOURIER_WALSH_TRIG_DOSSIER.md))**: Unifies cyclic discrete Fourier transforms, Boolean Walsh–Hadamard & Algebraic Normal Form decomposition, and trigonometric/Chebyshev recurrences.",
        "- **`LINEAR & ARITHMETIC CONSTRUCTS` ([`CONCEPTS/LINEAR_AND_ARITHMETIC_CONSTRUCTS_DOSSIER.md`](dossier://CONCEPTS/LINEAR_AND_ARITHMETIC_CONSTRUCTS_DOSSIER.md))**: Covers arithmetic invariants (`gcd`, `lcm`, `ord`, `phi`, `tau`, `omega`, `rad`) alongside linear-spectral operators (`rank`, `nullity`, `det`, `tr`, `proj`, `eig`, $K_6$ cut-cycle Hodge `Laplacian` $D^* D = 6I - J$, and block Schur kernel isomorphisms).",
        "- **`ISO/IEC 40314` (MathML) ([`CONCEPTS/MATHML_PRESENTATION_AND_CONTENT_DOSSIER.md`](dossier://CONCEPTS/MATHML_PRESENTATION_AND_CONTENT_DOSSIER.md))**: Couples Presentation MathML (`<mi>/<mn>/<mo>/<mrow>/<msub>/<msup>/<mfrac>`) with Content MathML (`<apply>/<csymbol>/<ci>/<cn>`), OpenMath Content Dictionaries, `<semantics>` parallel markup, and the four Unicode invisible operators (`U+2061..U+2064`).",
        "- **`ISO 80000-2` (Mathematical Typography) ([`CONCEPTS/ISO80000_TYPOGRAPHIC_AND_UNIT_DISAMBIGUATION_DOSSIER.md`](dossier://CONCEPTS/ISO80000_TYPOGRAPHIC_AND_UNIT_DISAMBIGUATION_DOSSIER.md))**: Maintains typographic separation between upright roman fixed constants/operators/SI units ($\\mathrm{d}, \\mathrm{e}, \\mathrm{i}, \\mathrm{Hz..GeV}$), *italic* ranging variables/quantities ($x, E, c, h$), **bold** vector/tensor fields ($\\mathbf{E}, \\mathbf{B}$), descriptive vs. index subscripts ($K_{\\mathrm{cd}}, N_{\\mathrm{A}}, k_{\\mathrm{B}}, G_{\\mathrm{F}}$ vs. $x_i$), half-open intervals $[0, m)$, and $0 \\in \\mathbb{N}$.",
        "- **`ISO/IEC 19775` (X3D Scene Graphs) ([`CONCEPTS/X3D_SCENE_GRAPH_LIGHTING_AND_VIEWPOINT_DOSSIER.md`](dossier://CONCEPTS/X3D_SCENE_GRAPH_LIGHTING_AND_VIEWPOINT_DOSSIER.md))**: Maps 3D `<Transform>` DAG inheritance, `DEF/USE` occurrence instancing (`occurrence != state`), `<ROUTE>` event chains, `<Profile>` reader sub-families, `<ProtoDeclare>` parameterized templates, `<Viewpoint>` frustum projection, and `<SpotLight>` umbra/penumbra/shadow cones (`K_cd = 683 lm/W`, $\\Delta E = -\\Delta U$).",
        "- **`ISO 10303` (STEP CAD B-Rep) ([`CONCEPTS/STEP_BREP_TOPOLOGY_AND_DATUM_DOSSIER.md`](dossier://CONCEPTS/STEP_BREP_TOPOLOGY_AND_DATUM_DOSSIER.md))**: Separates metric geometry from boundary topology (`B-Rep`), establishes co-edge boundary cancellation $\\partial_1 \\circ \\partial_2 = 0$, Euler–Poincaré $\\chi = V - E + F$, EXPRESS domain validation rules, and ordered `[A | B | C]` Datum Reference Frames (`'<' '=' '>' ^ 0x7F = 'C' 'B' 'A'`).",
        "- **`PRCT` (Projection, Residual, Cocycle & Tomography) ([`CONCEPTS/PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md`](dossier://CONCEPTS/PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md) & [`Frame Presentations & Zero-Residual Mutual Constraint`](dossier://PRESENTATION/PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md))**: Unifies the **Four-Cell Disagreement-Signature Contingency Atlas** ($\\Sigma(x; y) \\in \\{\\varnothing, \\{1\\}, \\{0\\}, \\{0,1\\}\\}$, proving why single-null cells $U_2 = 0$ or $E_{12} = 0$ force `xor_gap = 1`), the **$n$-Hop Schreier Projective-Line Zipper** $\\kappa_r(s,t) = \\ell_r(s)\\oplus\\ell_r(t)\\oplus\\ell_r(s\\oplus t)$ (`4,680 / 4,680` associator triples across $r=1..4$), **`192 = 16 x 12` basin syndrome-weight equipartition**, co-rank-1 parity membrane `{0,3,5,6}` vs `{1,2,4,7}`, `(7, 93, 120)` `24`-state disjoint sphere packing, width-128 Klein-Four involutions `(V, C, R, N)`, push/pop section cocycles `(S, D, R)`, rational projective splits $z = Pz + Qz$, `'P','R','C','T'` $\\leftrightarrow$ `'/', '-', '<', '+'`, and tomography witnesses `(1, 0, 2, 1, 10, 3)`.",
        "- **Dependent-Type, Topos & Group-Module Abstractions ([`CONCEPTS/DTT_TOPOS_AUGMENTATION_AND_OPERATOR_DISSOLUTION_DOSSIER.md`](dossier://CONCEPTS/DTT_TOPOS_AUGMENTATION_AND_OPERATOR_DISSOLUTION_DOSSIER.md))**: Lifts fixed finite fixtures into involution eigenspaces ($\\tau^2 = \\mathrm{id}$), cyclic shift-difference extensions ($0 \\to \\ker H \\to \\mathbb{Z}^K \\xrightarrow{H} \\mathbb{Z} \\to 0$ with unique nondecreasing unit-span section $\\Phi(u)$ and $(\\mathbb{Z}/M)\\rtimes\\mathbb{Z} \\simeq B\\mathbb{Z}$), complementary deck splits $B = m + d$ ($X X^T - (m-d)J = Y Y^T$), group-ring augmentation filtrations ($I(G)/I(G)^2 \\cong G$ with two-point puncture $\\nabla(r, f)$), symmetric/alternating tensor trace splits, index-two parity splits, and Schur-complement memory coends ($\\int_0^\\infty C e^{-Dt} C^T\\,\\mathrm{d}t = A - E$).",
        "- **At-Rest Delta Cancellation & Semantic Typing ([`CONCEPTS/AT_REST_NON_CURVATURE_AND_SIGNIFICAND_WARDING_DOSSIER.md`](dossier://CONCEPTS/AT_REST_NON_CURVATURE_AND_SIGNIFICAND_WARDING_DOSSIER.md))**: Establishes the Delta-Cancellation Identity $\\Gamma(m; u, v, h) = P(m; u, h) + P(m; v, h) - P(m; u+v, h) = \\kappa(m; v, h) - \\kappa(m; v, \\sigma(u, h))$ directly from section carries without importing extraneous curvature heuristics, separates semantic value from residual placement (`PRIOR-COLLAPSE`, `NEXT-SCENE`, `PHASE-NUMERAL`), records periodic residue patterns, and tracks five-level epistemic provenance warrants (`MEASURED | DOCUMENTED | DERIVED | HYPOTHESIS | OPEN_PROBLEM`).",
        "- **Intra-Slice Lifecycle & Mutual-Exclusion Covers ([`CONCEPTS/SLICE_LIFECYCLE_OPENER_DEVOLVER_AND_MUTUAL_NOT_COVERS_DOSSIER.md`](dossier://CONCEPTS/SLICE_LIFECYCLE_OPENER_DEVOLVER_AND_MUTUAL_NOT_COVERS_DOSSIER.md))**: Traces unit-span sections $\\Phi(m; u)$ across widths $m = 1..s+1$ (`Impulse Opener` $\\to$ `Unit-Density Condensate` $\\to$ `Chiral Decay Devolver` $\\to$ `Zero Tail`), five coupled opener-devolver pairs, opposite-category reversal co-annihilation proving every slice sum equals its own starting address $\\sum_{j=B(s)}^{B(s+1)-1} a(j) = s\\cdot 2^{s-1} = B(s)$, and mutual-exclusion covers $W(r, n, k)$ with Pascal peel-away $F(r, n, k) = \\sum_{j=0}^n \\binom{n}{j} W(r, j, k)$ ($W(2, n, 2)$ even-row covers).",
        "- **Arbitrary Sub-Family Implication & $H$-Incidence Pair Reconstruction ([`CONCEPTS/H_INCIDENCE_PAIR_RECONSTRUCTION_MIXED_DEFECT_AND_AMBIGUITY_BOUNDARY_DOSSIER.md`](dossier://CONCEPTS/H_INCIDENCE_PAIR_RECONSTRUCTION_MIXED_DEFECT_AND_AMBIGUITY_BOUNDARY_DOSSIER.md))**: Evaluates arbitrary observation subsets $J \\subseteq \\Omega$, reconstructs integer pairs via two-column $H$-incidence factorization $H^T = Q K = S D K$ ($Q(n,k) = \\lfloor n/k \\rfloor$ composed with divisibility $D(n,k) = [k \\mid n]$) without external bitwise primitives, recovers remainder differences via 4-point mixed defect $\\sum_{j \\ne 0} \\Xi(u, v, v+j) = \\rho(v,h) - \\rho(u,h)$, characterizes composed two-stage ambiguity boundaries $B(R \\circ p, E)$ and retained-row nullity $\\mathrm{rank}(B) - \\mathrm{rank}(B|_J)$, and uses direct zero-eponym algebraic notation.",
        "- **Description as Subject, 16 Binary Limits & 5 Spatial Displacements ([`CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md`](dossier://CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md) & [`PRESENTATION/PRESENTATION_DOSSIER.md`](dossier://PRESENTATION/PRESENTATION_DOSSIER.md))**: Organizes the 16 `[8,4,4]` codewords (`0000..1111`) into five spatial notation displacements—adjacency (`3x`), horizontal fraction line (`Top / Bottom` with curvature-radius reciprocity $\\kappa = 1/R$), upward superscript (`x^1`), downward subscript (`x_1`), and threshold operator mask—alongside the period-6 cyclic orbit `142857` (`142857 * 7 = 999999`) while removing artificial radial and one-way directionality biases.",
        "- **Local/Global Boundary Blindspot & Symmetric File Co-Incidence ([`CONCEPTS/SUBSTRATE_LOCAL_OUTSIDE_BLINDSPOT_AND_JARGON_CODEX_DOSSIER.md`](dossier://CONCEPTS/SUBSTRATE_LOCAL_OUTSIDE_BLINDSPOT_AND_JARGON_CODEX_DOSSIER.md))**: Diagnoses local-versus-global representation blindspots across historical terminology and replaces directional `out_deg`/`in_deg` citation graphs with exact symmetric co-incidence $I(f, g) = I(g, f)$ ($I - I^T = 0$).",
        "- **`4096` Finite Specimen & Verification Standards ([`CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md`](dossier://CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md) & [`METHODS.md`](dossier://METHODS.md))**: Exhaustively verifies the five $4096 = 2^{12}$ specimen theorems (`16^3 = 4096` linear `[7,4,3]` $H$-sections yielding `1` unique $M$-equivariant section $q_{\\mathrm{sec}}$; `2^12 = 4096` 12-axis Formal Concept Lattice with `2048 + 2048` split and Duquenne–Guigues basis; `16 x 256 = 4096` `[8,4,4]` coset-byte cells; `16^3 = 4096` 3-lens idempotence benches and `64^2 = 4096` Core-ASCII pairs; `lcm(3,4,6) = 12` period lock, die Petrie equator, `280/d` Fourier unblinder, cubic glue $W = (U^3-U)/24$, Dirichlet Green's inverse, and $Z - C = W - M$) plus **`4096 = 256 x 16B` syndrome-masked bit-selective shared-page routing** (`0x000..0xFF0`, `(slot & ~aft) | (src & aft)`).",
        "",
        "## 3. Five-Archetype Scene Partition (`1 + 1 + 4 + 16 + 11 = 33`), Twelve-Pillar Continuum & Five-Level Complements",
        "",
        "### 3.1 Five Null-Place Scene Archetypes (`1 + 1 + 4 + 16 + 11 = 33`) & Four Greek Regimes (`4 + 2 + 8 + 7 = 21`)",
        "",
        "| Archetype | Scene Count | Defining Null-Place Condition | Canonical Witness Scene |",
        "|---|---:|---|---|",
        f"| **`I` — Null Boundary Exclusion (`E = 0`)** | `{arch_counts['I']}` | $\\lvert H(p)\\rvert = \\lvert K\\rvert$, $\\lvert N(R)\\rvert = 0$, Contingency `(1, 3, 0, 0)`, `xor_gap = 0` | `{arch_members['I'][0]}` |",
        f"| **`II` — Free Cartesian Product ($\\lvert N(R)\\rvert = 0$)** | `{arch_counts['II']}` | $A(R) = I_1 \\times I_2$, $\\lvert H(\\Omega)\\rvert = 1$, Contingency `(1, 1, 1, 1)`, `xor_gap = 0` | `{arch_members['II'][0]}` |",
        f"| **`III` — Uniform Positive-Alias Bundle (`U_min > 0`)** | `{arch_counts['III']}` | $U_{{\\min}} > 0$, $\\lvert N(R)\\rvert > 0$, $\\lvert H(\\Omega)\\rvert = 1$ (no singular rank seam) | `{arch_members['III'][0]}` (+{arch_counts['III'] - 1} peers) |",
        f"| **`IV` — Mixed Regular/Singular Stratum (`U_min = 0 < U_max`)** | `{arch_counts['IV']}` | Regular $U = 0$ loci paired with $U > 0$ singular/symmetric seams, $\\lvert H(\\Omega)\\rvert = 1$ | `{arch_members['IV'][0]}` (+{arch_counts['IV'] - 1} peers) |",
        f"| **`V` — Intrinsic Gauge / Singularity ($\\lvert H(\\Omega)\\rvert > 1$)** | `{arch_counts['V']}` | $\\max \\lvert H(\\Omega; x)\\rvert > 1$ due to surviving gauge/scale/divisor nullspace | `{arch_members['V'][0]}` (+{arch_counts['V'] - 1} peers) |",
        "",
        f"Across the `21` typed Greek operations (`methodologies/internal_relations_and_registry.py`), the companion classification partitions cleanly as **`4 + 2 + 8 + 7 = 21`**: **`G1`** (`4` injective `U = 0`: {g1_list_s}), **`G2`** (`2` orthogonal direct products $\\lvert N(R)\\rvert = 0$ on `8 x 16 = 128`: {g2_list_s}), **`G3`** (`8` singleton-joint fiber quotients: {g3_list_s}), and **`G4`** (`7` non-singleton symmetry/torsion fibers: {g4_list_s}).",
        "",
        "### 3.2 Twelve-Pillar Parameter-Free Continuum Synthesis (Pillars 1–12)",
        "",
        "1. **Pillar 1 — Euclidean & Polynomial Quotient-Remainder Rigidity**: Unique $P_s + Q_s = \\mathrm{id}$ decomposition across $\\mathbb{Z}$ and $F[x]$, Hermite floor partition $\\sum_{j=0}^{m-1} \\lfloor x + j/m \\rfloor = \\lfloor m x \\rfloor$, and universal carry cocycle $\\kappa_m(x, y) \\in \\{0, 1\\}$.",
        "2. **Pillar 2 — Sylvester Semigroups, Beatty Partition & Monotone-Mask Fourier Ranks**: Exact genus $g(m, b) = ((m-1)(b-1)-(\\gcd-1))/2$ (`30 -> 0` collision groups on $m \\in 2..128$), Christoffel cut-and-project gap indicators, and DFT rank $m - \\gcd(m, k)$ (`k = 2, 4` drop rank on `(7, 10)`, restored by `280/d`).",
        "3. **Pillar 3 — Sectioned-Epimorphism Cohomology & Noncommutative Duhamel Zippers**: Exact Schreier 2-cocycle $c_s(y_1, y_2)$, $n$-hop projective-line zipper $\\kappa(s,t) = \\ell(s)\\oplus\\ell(t)\\oplus\\ell(s\\oplus t)$, ternary heap $[a, b, c]_G = a b^{-1} c$, and finite-product telescopic zipper $R_{u \\gg v}$.",
        "4. **Pillar 4 — Bockstein Integral Saturation, Prime-Power Decoupling & $PG(r-1, q)$**: Saturation ceiling $k \\le v_p(W)$, CRT decoupling, and simplex codes $[n_r, r, q^{r-1}]_q$ with `[7, 4, 3]` / `[8, 4, 4]` as the $(r, q) = (3, 2)$ specimen.",
        "5. **Pillar 5 — Divided Differences, Dynamic Schur Separation & Cahn–Hilliard Cancellation**: Peano B-spline kernel $D_r f$, `K_2` vs `K_8` static-Schur equivalence ($K_{\\mathrm{eff}}=5/2$) / `4x` interior variance & Mori–Zwanzig memory separation, Petersen `1 + 5 + 4 = 10` projectors, and $V_{\\mathrm{stat}}(\\lambda)/\\tau_{\\mathrm{amp}}(\\lambda) = \\gamma \\theta \\lambda$.",
        "6. **Pillar 6 — Multiply-Free $\\mathrm{GF}(2^3)$ Hardware Contraction**: Exact shifts, XORs, and parallel prefix carries with zero general hardware multipliers.",
        "7. **Pillar 7 — Disagreement-Signature Tomography & Two-Stage Ambiguity**: Subgroup-closure gap `xor_gap`, zero-sum gauge pressure $p_j = \\lvert K\\rvert z_j - \\sum_k z_k$, and composed boundary $B(R \\circ p, E)$.",
        "8. **Pillar 8 — Complement-Transfer, Run Couple, All-Splits Seam-Carry, Semigroup Gaps & `[8,4,4]` Coset Sums**:",
        "   - **`2`-Adic Complement-Transfer Involution**: Bitwise complementation $n(z) = -1 - z$ on $\\mathbb{Z}_2$ conjugates positive and negative Collatz branches ($n \\circ T_+ \\circ n = T_-$) and reflects width-$w$ walls via $(2^w - 1) - r = (2^w - 1) \\oplus r$.",
        "   - **Zero-Net-Mass Affine Run Couple & Odd-Step Logarithmic Bound**: Across all $2^L$ parity runs $v \\in \\{0, 1\\}^L$, lever masses $\\mu(v) = 2^L - 3^{\\mathrm{wt}(v)}$ satisfy $\\sum_v \\mu(v) = 4^L - (1+3)^L = 0$ while carry torques satisfy $\\sum_v C(v) = L \\cdot 4^{L-1}$, with cycle equipoise $\\Delta = u - v = 0 \\iff C = \\mu u$ and cycle-free odd-step bound $\\ln\\prod_{\\text{odd}}(1 + \\frac{1}{3x_j}) \\le \\frac{1}{3x_0} + \\frac{1}{9}\\ln\\frac{x_0+3k-5}{x_0-2}$ ($x_0 \\ge 3$).",
        "   - **All-Splits Seam-Carry Return & Three-Rulers Semigroup-Gap Descent**: Every cut $r = a b$ yields $\\Delta_r = \\Delta_a + \\Delta_b + \\mu_a \\eta + \\mu_b \\xi$ across seam $v_a + M_a \\eta = u_b + W_b \\xi$ (`11,098` cuts of `789` first crossings for $3 \\le m \\le 16$: `0` prefix descents, `2,115` cuts with neither part descending, `10,701` led by $\\mu_b \\xi$; `canary = {cycle}` for $m \\le 28$, asymptotic closure open), and strict drop $\\Delta \\ge 1$ holds iff $C \\notin \\langle M, \\mu\\rangle \\iff C \\notin \\langle W, \\mu\\rangle$.",
        "   - **`[8,4,4]` Ternary Gain Coset Sums**: Summing $3^{\\mathrm{wt}(v)}$ over the 16 cosets of `[8,4,4]` at $L = 8$ concentrates `7696` onto `[8,4,4]` (`1 + 14*81 + 6561 = 7696`), `3600` onto each of the `7` even non-code cosets, and `4080` onto each of the `8` odd cosets via Walsh power $(-8)^{L/2} = 4096$.",
        "9. **Pillar 9 — Non-Von-Neumann `1.000x` `[8,4,4]` Stream Carriers, Non-Reconstructing $\\mathrm{GF}(8)^2 \\times \\mathrm{GF}(2)$ Trace ALU & Law-4 Jitter Retiming**: `0x9655330F` `EpochInverse` stream bijection (`O(1)` 2-byte page random access & 1-pass backward checkpoint recovery), non-reconstructing $\\mathrm{GF}(8)$ trace multiplication & full-adder (`0` word rebuilds, `0` lookup tables), `11.36`-bpw headerless Fano-Octave `[8,4,4]` packer & 8-bit `pext` orthogonal pair packing, Law-4 codeword arrival-jitter rescue (`15/15`), Bayes-reverse ownership $Q_{h,s}$ from discarded softmax LSE residuals, `WAY`-bit conjugate RoPE, and `(7, 93, 120)` sphere packing (`NAX8 = 192`).",
        "10. **Pillar 10 — Dispersive-Gravitational Radio Science, Ordered Two-Plane Lens Curl, Port-Sum Homodyne Self-Calibration & Bose–Fermi Stabilizer QEC**: Voyager `16.022 h` simultaneous-vs-OWLT endpoint-support split, weak-field GR ($1+\\gamma=2$) / magnetized dual-circular cold-plasma inversion + two-step spectral/rate column separation + Voyager 2 PWS `-3` DN (`79 -> 76`) multiplexer calibration inversion, ordered two-plane gravitational-lens Jacobian curl $A - A^T = b[U_2, U_1]$ & Tolman–Klein electro-gravito-thermal lapse $N(x)$ inversion, balanced-detector port-sum gain-imbalance self-calibration & zero-power skew gyrator lag recovery, unimodular $15\\sigma_{\\mathrm{SB}} e^4 m_{\\mathrm{e}} c = 16\\pi^5 k_{\\mathrm{B}}^4 \\varepsilon_0^2 R_\\infty$, infinite-Fock Bose–Fermi stabilizer syndrome equivalence $\\Pr_B(Hn\\equiv s) = \\Pr_F(H\\varepsilon\\equiv s)$, and order-6 `256 = 136 + 120` 4-qubit symplectic Paulis (`(20,20,40,40)` vs `(19,16,38,32)` -> `(1,4,2,8)`).",
        "11. **Pillar 11 — Non-Abelian Gauge Holonomy, Sparse Cographic Cut-Distance $\\lambda(G)$, Complement-Polarized Horn Closure, Projective Möbius & Turyn Golay `[24,12,8]`**: Sparse cographic cut-distance $d_{\\min}(\\ker_{\\mathbb{Q}} C_{\\mathrm{fund}}) = \\lambda(G)$ fault repair & float-free Cayley $\\mathrm{SO}(3,\\mathbb{Q})$ abelian-blind loop curvature + alternate-tree single-fault matrix recovery, complement-polarized zero-hallucination Horn closure $\\iota(x) = (x, \\mathbf{1}_n \\oplus x)$ & $2\\times 2$ Berkson collider minors ($\\Delta = \\det H$), 1-step 3-trial $\\mathrm{PGL}_2(\\mathbb{Q})$ projective Möbius cross-ratio, tropical $(\\min,+)$ convex-hull tie-crease roots, schedule-confluent Knaster–Tarski cyclic fixpoints, Asymmetric Operator Equipoise, apposed remainders $V(x)+V_{\\mathrm{app}}(x)=x$, and Chiral Turyn Extended Binary Golay `[24,12,8]` (`4,096 = 2,325 + 1,771`, `759` octads) + `8/8` pin-localized $C_{\\mathrm{pin}}^2 = -I_{256}$.",
        "12. **Pillar 12 — Prime Constants, Dedekind–Kummer `PrimeIdeal` Splitting, Euler-Mass Peeling, Unit-Order Census & Torus Lenses**: Unobstructed Dedekind–Kummer splitting on $\\mathbb{Q}(\\zeta_7)$ and the $\\mathrm{Disc} = 169 = 13^2$ real cubic subfield $x^3+x^2-4x+1=0$ of $\\mathbb{Q}(\\zeta_{13})$ with Kummer reagent $\\beta_i$ ($v_{\\mathfrak{p}_i}(p)=e_i$), Dedekind's 1878 cubic $x^3+x^2-2x+8$ at essential index divisor $p=2$ (`2Z_K = p_1 p_2 p_3` via maximal-order Frobenius idempotents), closed-form cyclotomic valuation $v_p(\\Phi_n(b))$ & Zsigmondy's 5 exceptions, 5-prime decimal monoid $M_{\\{3,7,11,13,37\\}}$ (`278 -> 142,857`, `477 -> 999,999`) with unique top-prime peeling inverse of Euler's reciprocal mass $M(S) = \\prod \\frac{p}{p-1}$, universal unit-order census $T(n,k)$ & Prime-Delta $D(p,k)$, five $D=3$ locks (`[(2,3),(13,2),(25,2)]`), Cornacchia $169x^2+9y^2=p$ + torus unitarity $\\frac{169}{160}-\\frac{9}{160}=1$, floor/ceiling partition $\\mathbb{Z}=\\mathrm{Im}(f)\\sqcup\\mathrm{Im}(c)$, and parity rank ladder (`Rank-2 -> [7,4,3] -> [8,4,4]`) + $p=17$ cross-polytope sphere alignment.",
        "",
        "### 3.3 Step Transitions, Conservation Identities & Five-Level Complements",
        "",
        "- **Step Transitions**: Inside a scene, individual states undergo step updates (`x -> q(x)`, `D - h = m(q'-q) + (r'-r)`, `Delta E = -Delta U`, `W x_L = M x_0 + C`).",
        "- **Standing Conservation Identities**: Summed or intersected across the full domain, directional terms cancel into equilibrium identities (`lhs - rhs = 0`: `U + E - M = 0`, `sum_h Omega = 0`, `sum_v mu(v) = 0`, `C * E = 0`, `I - I^T = 0`).",
        "- **Five Typed Negation/Complement Operations**: Every dossier keeps distinct (1) 7-bit register complement `0x7F ^ c`, (2) width-$w$ wall complement `(2^w - 1) ^ x` (and `2`-adic $n(z) = -1 - z$), (3) carrier-relative exclusion $K \\setminus H(x; J)$, (4) forbidden marginal pairs $N(R) = (I_1 \\times I_2) \\setminus A(R)$, and (5) floor/ceiling section swap $\\lfloor x \\rfloor + (-\\lfloor -x \\rfloor) \\in \\{0, -1\\}$.",
        "",
        "## 4. Complete Table of All 33 Verified Equation Domains & Joint Compatibility Metrics",
        "",
        "| # | Domain Reference `domain:scene_name` | Arch. | $\\lvert K\\rvert$ | Routed Alphabet Roles | $\\lvert H(p)\\rvert$ | $\\lvert H(f)\\rvert$ | $\\lvert H(\\Omega)\\rvert$ | `U(Obs 1)` | `M(x)` | Signed Contrast $D(\\nu)$ | Marginal Grid, Attained & Impossible Pairs |",
        "|---:|---|---|---:|---|---|---|---|---|---|---|---|",
        *scene_atlas_rows,
        "",
    ]
    num_duel3_mod.write_relativized_md(
        concept_dir / "00_SCENE_AND_INDEX_ATLAS.md",
        "\n".join(concept_atlas),
        dossiers_root,
    )

    # 4. Generate all 12 Numeral & Radix Dossiers (`NUMERALS/NUM_00..NUM_11`) and Atlas
    numeral_index_rows = num_duel3_mod.build_numeral_dossiers(
        dossiers_root=dossiers_root,
        ax_mod=ax_mod,
        bit_router_mod=bit_router_mod,
        scene_cache=scene_cache,
        greek_op_cache=greek_op_cache,
        ten_level_mod=ten_level_mod,
    )

    # 5. Write `CROSS_DOSSIER_SYNTHESIS_AND_EVOLUTION_LEDGER.md` in `dossiers_root`
    from collections import Counter
    sizes = Counter()
    mixed = 0
    for domain in ax_mod.ALPHABET_SCENE_REFS:
        records = ax_mod.law_output_rows(ax_mod.law_scene_rows(domain))
        fibers = Counter((first,further) for _,first,further in records)
        sizes.update(fibers.values())
        mixed += min(fibers.values()) == 1 < max(fibers.values())
    if (len(ax_mod.ALPHABET_SCENE_REFS)!=33 or mixed!=11 or
            sizes != {1:1205,2:57,3:8,4:14,6:2,8:2,12:1,14:1,16:3}):
        raise ValueError("Revisit DELTA-04 against the actual joint fibers")
    synthesis_md = [
        "# Cross-Domain Structural Theorem & Identity Ledger (`DELTA-01..DELTA-58`)",
        "",
        "> **Scope**: Synthesis of mathematical identities across all **165** standalone files (`139` indexed roles across `8` Functionality Fields in [`FIELDS/01..08/`](dossier://FIELDS/README.md) and `19` standalone demonstrators) uniting [`WHY_2026_WORLD_IMPACT_AND_CORPUS_SYNTHESIS.md`](dossier://WHY_2026_WORLD_IMPACT_AND_CORPUS_SYNTHESIS.md), the Twelve-Pillar Parameter-Free Continuum Synthesis ([`CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md`](dossier://CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md)), [`CONCEPTS/SCENE_DOSSIER.md`](dossier://CONCEPTS/SCENE_DOSSIER.md) (`1 + 1 + 4 + 16 + 11 = 33`), [`BIT_BY_BIT_GUIDE.md`](dossier://BIT_BY_BIT_GUIDE.md), the finite `4096` specimen ([`CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md`](dossier://CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)), four international standards, and `PRCT` tomography.",
        "> **Core Principle**: Every row pairs a structural obstruction with its exact closed-form equation, non-commuting evaluation precedence, and minimal sufficient coordinates.",
        "",
        *implicative_math_engine.render_implicative_kernel_card(
            role_id="ATLAS-CROSS-DOSSIER-SYNTHESIS",
            sym_disp="`DELTA-01..DELTA-58` (Cross-Dossier Synthesis & Twelve-Pillar Continuation)",
            op_name="Cross-Dossier Delta Synthesis and Methodology Evolution Ledger",
            primary_scene_ref="magnetic:section_independent_calibration",
            primary_sc=scene_cache["magnetic:section_independent_calibration"],
            low7=ord("D"),
            inv7=0x7F ^ ord("D"),
            inv7_ch=";",
            seat844_idx=15,
            seat844_p_word="slot-1111",
            bound_carrier="58 structural deltas (`DELTA-01..DELTA-58`) synthesized across all 165 active standalone files, 139 indexed roles, 8 Functionality Fields, 33 scenes, 19 demonstrators, and 12 continuum pillars",
            bound_quotient="Delta-Cancellation $\\Gamma(m; u, v, h) = \\kappa(m; v, h) - \\kappa(m; v,\\sigma(u, h))$ and arbitrary sub-family evaluation ($J \\subseteq \\Omega$)",
            bound_section="At-rest symmetric co-incidence section $I(f,g) = I(g,f)$ with $I - I^T = 0$, `2`-adic complement-transfer $n(z) = -1 - z$, and parallel offset evaluation",
            bound_void="Residual placement strata (`PRIOR-COLLAPSE`, `NEXT-SCENE`, `PHASE-NUMERAL`), five-archetype null places, and impossible joint output pairs $N(J)$",
            selective_null_desc="$U(x; A) = 0, |D(A; q)| = 0, C(y) = 0, \\sum_v \\mu(v) = 0, I - I^T = 0$",
            are_oeis="Signed cut-balance sequence $a(n) = D(\\nu; h)$, Euclidean quotient $\\lfloor n/k \\rfloor$ and remainder $n \\bmod k$, divisibility $[k \\mid n]$, dyadic slice start $s \\cdot 2^{s-1}$ and length $(s+2)2^{s-1}$, and `[8,4,4]`/`[7,4,3]` Hamming enumerators",
            not_oeis="Zero residual defect under balanced summation, zero-net-mass run couple ($\\sum \\mu(v) = 0$), and symmetric co-incidence ($I - I^T = 0$)",
            collapsible=True,
        ),
        "---",
        "",
        "## 1. Complete Census of Cross-Dossier Structural Insights (`DELTA-01` .. `DELTA-58`)",
        "",
        "| Delta ID | Primary Corpus Locus | Structural Difference Identified | Resulting First-Principles Law |",
        "|---|---|---|---|",
        "| **`DELTA-01` (Idempotent Projections vs. Residual Operators)** | [`MOD/MOD_DOSSIER.md`](dossier://MOD/MOD_DOSSIER.md), [`Q/Q_DOSSIER.md`](dossier://Q/Q_DOSSIER.md), [`RESIDUAL/RESIDUAL_DOSSIER.md`](dossier://RESIDUAL/RESIDUAL_DOSSIER.md) | Remainder reduction `x mod m` is idempotent ($q^2 = q$), whereas integer scaling $\\lfloor b x / m \\rfloor$ is non-idempotent ($q(3)=4, q(4)=5$). | Symbolic operators split into **idempotent projections** ($P_s^2 = P_s$: `mod`, `&`, `LAT-P`, `GR-kappa`) and **complementary kernel residuals** ($Q_s = I - P_s$: `//`, `-`, `RESIDUAL`, `GR-epsilon`). |",
        "| **`DELTA-02` (Constant Subtraction vs. Bitwise XOR Carry Jump)** | `LAT-A..LAT-Z`, `GR-alpha..GR-omega`, `VAR-*` | All 26 Latin pairs satisfy `lower - upper = 32` AND `lower ^ upper = 32`. At Greek `pi` (`U+03A0`), `lower ^ upper` jumps to **`96 = 32 ^ 64`** while `lower - upper` remains `32`. | Constant integer difference ($y - x = 32$) does not imply constant bitwise XOR ($y \\oplus x \\in \\{32, 96\\}$) because bit-5 carry propagates into bit 6 at `0x03A0`. Variant glyphs (`VAR-*`) lack a case partner and therefore give zero-ambiguity (`U = 0`) pins. |",
        "| **`DELTA-03` (Four Distinct Zero, Empty, Alias & Exclusion Phenomena)** | `LAT-N` (`empty_source_not_zero`), `LAT-Z` (`holonomy_not_emission`), `OP-BANG`, `CONCEPT-SCENE` | In `empty_source_not_zero`, `rhs = -1` (empty real set `()`), `1/0` (`undefined`), `positive-domain at 0` (`outside-domain`), and `rhs = 0` (`solution (0)`) are distinct outcomes. | A single boolean `False` or scalar `0` conflates four mathematically distinct cases: (1) **excluded states** $K \\setminus H(x; J)$ ($E$), (2) **unresolved aliases** $H(x; J) \\setminus H(\\Omega; x)$ ($U$), (3) **balanced zero** ($C_a f = 0$), and (4) **empty or forgotten fiber** (`()` or $x - s(q(x))$). |",
        "| **`DELTA-04` (Which occurrences remain distinct?)** | `linear_elimination` and `dependent_constants` have singleton joint fibers throughout. In `port_dual_transport` the 75 occurrences occupy 56 singletons, eight doublets and one triple. | In 22 of the 33 domains every joint observation identifies its occurrence. Each remaining domain has both singleton and larger fibers. Across the domains 1,501 occurrences occupy 1,293 distinct records. Sizes 1, 2, 3, 4, 6, 8, 12, 14, 16 occur 1,205, 57, 8, 14, 2, 2, 1, 1, 3 times respectively. | In [the sensor law](dossier://FIELDS/08_PHYSICS/GR_11_LAMBDA_DOSSIER.md) the flux $ai+i^3$ and energy $c_0+ai^2/2+3i^4/4$ at zero current are $(0,c_0)$ for both $a=1,2$. The flux slope there is $a$. The reference remains visible while the slope varies. A shared record alone establishes no physical symmetry. |",
        "| **`DELTA-05` (Rank-Changing Singular Boundaries)** | `LAT-H`/`LAT-T` (`regular_lift_counterexample`), `LAT-V` (`magnetic_absolute_scale_return`), `OP-SLASH` (`action_coefficient_return`) | Away from `0`, the inverse fiber has size `1` or `2`; at `0`, Jacobian rank drops and the fiber expands to `'all-real'`, `'empty'`, or a 27-state degenerate valley. | Smooth derivative approximations break down at rank-changing loci; every domain explicitly separates its regular invertible stratum from its singular boundary stratum. |",
        "| **`DELTA-06` (Seven-bit complements and operator roles)** | `OPERATORS/OP_01..OP_20` and [`FIELDS/01..08`](dossier://FIELDS/README.md) | Exactly codes 37 through 62 have uppercase complements. The two slash roles share 47. Restoring a code leaves the choice of operation open. | The complement of code $c$ is $127-c$. The complement of an admissible graph consists of the excluded tuples in a specified domain of comparison. |",
        "| **`DELTA-07` (Address/Index Separation from Cardinal Value)** | [`CONCEPTS/INDEX_DOSSIER.md`](dossier://CONCEPTS/INDEX_DOSSIER.md), `LAT-G` (`123456789ABCDEF{0\\|G}`), `OP-COLON` | At display position `15`, `'0'` and `'G'` share ordinal index `15` while carrying distinct domain meanings; in `complement_section(m, B)`, index $x$ differs from value $V(m, B; x)$ by $\\beta(m, B; x)$. | An ordinal address never determines numeric value, and the shift $V(m, B; x) - x = \\beta(m, B; x)$ equals the exact count of omitted gap elements below $V(m, B; x)$. |",
        "| **`DELTA-08` (Consecutive Order-Trichotomy Ladder `'9' : ; < = >` $\\leftrightarrow$ `'F' 'E' 'D' 'C' 'B' 'A'`)** | `OP_12` (`:`), `OP_19` (`;`), `OP_14` (`<`), `OP_17` (`=`), `OP_15` (`>`), `OP_16` (`\\|`) | Codepoints `57..62` (`'9:;<=>'`) flip under `0x7F ^ c` in exact reverse order onto `70..65` (`'FEDCBA'`). | Order trichotomy `< = >` mirrors the ordered Datum Reference Frame `(C, B, A)`, while `:` and `;` mirror `E` (Exposure) and `D` (Difference). |",
        "| **`DELTA-09` (Phase-Sum & Carrier-Touch Coboundary Cancellation)** | [`R/R_DOSSIER.md`](dossier://R/R_DOSSIER.md) and [`RESIDUAL/RESIDUAL_DOSSIER.md`](dossier://RESIDUAL/RESIDUAL_DOSSIER.md) | At any single phase $h$, $V(m; d, x, h)$ retains sawtooth residual $\\Omega(m; d, x, h) = h - P(m; d, x, h) \\ne 0$, and bit walks retain odd steps; summing over all $m$ phases or taking $\\Delta w_t = w_t \\oplus w_{t-1}$ cancels the residual identically ($\\sum_h \\Omega_m = 0$, $\\sum_h V(m) = d x$). | A section residual $r(x; s) = x - s(q(x))$ is structured signal—the complementary projector $Q_s = I - P_s$ whose cyclic sum cancels cleanly while mediating carry cocycles $\\kappa(y_1, y_2; s)$ across blocks. |",
        "| **`DELTA-10` (10-Axis Interrogative Hierarchy & Multi-Letter Symbol Disambiguation)** | All dossiers + [`LOG`](dossier://CONCEPTS/LOG_DOSSIER.md), [`PI`](dossier://CONCEPTS/PI_DOSSIER.md), [`GF`](dossier://CONCEPTS/GF_DOSSIER.md), [`EXP/ZETA/MU`](dossier://CONCEPTS/EXP_ZETA_MOBIUS_DOSSIER.md), [`FOURIER/WALSH`](dossier://CONCEPTS/FOURIER_WALSH_TRIG_DOSSIER.md), [`LINEAR`](dossier://CONCEPTS/LINEAR_AND_ARITHMETIC_CONSTRUCTS_DOSSIER.md) | Flat 1-level tables obscured how multi-letter symbols (`GF`, `pi`, `log`) conflate independent objects across contexts. | Separates overloaded multi-letter constructs explicitly (`GF(p^k)` vs. generating function $H_L(z)$ vs. Fermi $G_F$; projection $O(S; -)$ vs. $\\Pi_{\\text{prod}}$ vs. $\\mathrm{PrimeCount}(x)$ vs. $\\pi$; $\\ln$ vs. `ind` vs. $\\nu_p$ vs. $\\ln 2$) and indexes each across all interrogative dimensions. |",
        "| **`DELTA-11` (Explicit Availability & Law-Derived Annihilators $C \\cdot E = 0$)** | All domain verification modules | Admissibility checks, partial availability $(0, \\mathrm{unavailable})$ vs. $(1, O_j(x))$, and linear compatibility were previously tracked separately. | Unifies every finite domain under explicit availability relations and dependent-row Gaussian annihilators $C \\cdot E = 0$ ($\\ker C = \\mathrm{im}\\,E$), alongside full bilinear increments $\\Delta F = C\\Delta E + E\\Delta C + \\Delta C\\Delta E - \\Delta S$. |",
        "| **`DELTA-12` (Numerals as 5-Axis Dilation Operators of Slice Index `s = N + m - 1`)** | `NUMERALS/NUM_00..NUM_11` and [`00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md`](dossier://NUMERALS/00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md) | Digits `'0'..'9'` (`0x30..0x39`) mirror `'O'..'F'` (`0x4F..0x46`) under `0x7F ^ c`, partition `0..9` into $V = \\{0,1,2,4,5,7,8\\}$ ($\\det X = 7$) and $C = \\{3,6,9\\}$ ($\\det Y = -3$), and complete a unimodular $16 \\times 16$ matrix ($\\lvert\\det\\rvert = 1$) via the 6 anchor rows `(9, 10, 12, 14, 15, 0)`. | Numerals act as the structural dilators of slice index $s = N + m - 1$ across scale ($2^s, L(s), B(s)$), phase ($D(h) = 2A(h) - N$), gap space ($y_x = x + \\beta(7, 10; x)$), carry time ($u_j = a_j + 10c_j - c_{j+1}$, $T^6 = I$), and the 16-address incidence matrix. |",
        "| **`DELTA-13` (Role-Specific Anchoring, Bidirectional Determination & Impossible Marginal Pairs)** | All role dossiers | Generic boundary rows hid interior aliasing, one-way implication checks missed inverse non-determination, and intra-domain exclusions were conflated with forbidden marginal output pairs $N(R) = U(R) \\setminus A(R)$. | Anchors each symbol on its own glyph or maximal-ambiguity interior witness, tests both implication directions (`Obs 1 => Obs 2` and `Obs 2 => Obs 1`), separates local exclusions $E(x; J)$ from impossible pairs $\\lvert N(R)\\rvert$, and tracks higher-arity join residuals across coupled domains. |",
        "| **`DELTA-14` (`EQUIPOISE`: `{3, 6, 9}` Cuts, Centered Equilibrium $E(h) = m y(h) - d$, Mutual Constraints & Spinodal Curvature Cancellation)** | [`CONCEPTS/EQUIPOISE_DOSSIER.md`](dossier://CONCEPTS/EQUIPOISE_DOSSIER.md) | Treating equilibrium as a flat scalar `0` conflated display balance $0 \\in Y_E$, cocycle identity $0 \\in Y_R$, and remainder `r = 0`, masked internal 3-cycle circulation `(1,1,1)`, and hid how `{3, 6, 9}` cuts partition `[10, 6, 4]` $\\leftrightarrow$ `[8, 4, 4]` $\\leftrightarrow$ `[7, 4, 3]`. | Unifies equilibrium across `{3, 6, 9}` cuts at `1/3, 2/3, 1`, centered display $E(h) = m y(h) - d$ ($\\sum E(h) = 0$), 9-slot centered frame, mutually constraining observation locus $\\operatorname{Eqp}_{(O,E)}$, `[8,4,4]` vs. `[7,4,3]` puncture splitting, relative motion $D - h = m(q'-q) + (r'-r)$, Cahn–Hilliard curvature cancellation $V_{\\mathrm{stat}}(\\lambda)/\\tau_{\\mathrm{amp}}(\\lambda) = \\gamma\\theta\\lambda$, and All-Splits Return Equipoise. |",
        "| **`DELTA-15` (`ISO/IEC 40314` MathML Parallel Markup, OpenMath & Invisible Operators)** | [`CONCEPTS/MATHML_PRESENTATION_AND_CONTENT_DOSSIER.md`](dossier://CONCEPTS/MATHML_PRESENTATION_AND_CONTENT_DOSSIER.md), `OP_18..OP_20` | Visual presentation markup (`<mi>/<mn>/<mo>/<mrow>`) under-specifies mathematical meaning without Content MathML (`<apply>/<csymbol>`), OpenMath CDs, and invisible operators (`U+2061..U+2064`). | Establishes `OP-DOT` (`'.' ^ 'Q' == 0x7F`), `OP-SEMICOLON` (`';' ^ 'D' == 0x7F`), `OP-UNDERSCORE-SCRIPT` (`'_' ^ ' ' == 0x7F`), and `CONCEPT-MATHML`, mapping `<semantics><annotation-xml>` directly onto joint presentation-and-content verification. |",
        "| **`DELTA-16` (`ISO 80000-2` Typographic Discipline: Upright Constants/Units vs. Italic Variables)** | [`CONCEPTS/ISO80000_TYPOGRAPHIC_AND_UNIT_DISAMBIGUATION_DOSSIER.md`](dossier://CONCEPTS/ISO80000_TYPOGRAPHIC_AND_UNIT_DISAMBIGUATION_DOSSIER.md) | Plain ASCII collapses upright constants and SI units ($\\mathrm{d}, \\mathrm{e}, \\mathrm{i}, \\mathrm{m}, \\mathrm{C}$) onto italic variables ($d, e, i, m, C$). | Maintains ISO 80000-2 posture rules (upright roman fixed constants/operators/units vs. *italic* ranging quantities vs. **bold** vectors/tensors, descriptive vs. index subscripts, half-open intervals $[0, m)$, and $0 \\in \\mathbb{N}$). |",
        "| **`DELTA-17` (`ISO/IEC 19775` X3D Scene Graphs, Instancing & Umbra/Penumbra Illumination)** | [`CONCEPTS/X3D_SCENE_GRAPH_LIGHTING_AND_VIEWPOINT_DOSSIER.md`](dossier://CONCEPTS/X3D_SCENE_GRAPH_LIGHTING_AND_VIEWPOINT_DOSSIER.md) | Connected 3D scene-graph instancing and spotlight attenuation directly to finite observation domains. | Maps `DEF/USE` instancing onto `occurrence != state`, `<Transform>` DAGs onto coordinate inheritance, `<ROUTE>` onto causal chains, `<Viewpoint>` onto projection collapse, and `<SpotLight>` (`K_cd = 683 lm/W`) onto Umbra (`H(Omega)`), Penumbra (`U`), and Shadow (`E`) with $\\Delta E = -\\Delta U$. |",
        "| **`DELTA-18` (`ISO 10303` STEP B-Rep Geometry/Topology Separation & Datum Reference Frames)** | [`CONCEPTS/STEP_BREP_TOPOLOGY_AND_DATUM_DOSSIER.md`](dossier://CONCEPTS/STEP_BREP_TOPOLOGY_AND_DATUM_DOSSIER.md) | Geometric coordinates and topological boundary incidence play distinct non-interchangeable roles in solid modeling. | Unifies `oriented_edge` co-edge cancellation ($\\partial_1 \\circ \\partial_2 = 0$), Euler–Poincaré $\\chi = V - E + F$, strict Geometry vs. Topology separation, EXPRESS `WHERE`-rule fences, and ordered `[A \\| B \\| C]` Datum Reference Frames (`'<' '=' '>' ^ 0x7F = 'C' 'B' 'A'`). |",
        "| **`DELTA-19` (`PRCT`: Disagreement Signatures, Klein-Four Sheets, Rational Projectors & Zero-Sum Pressure)** | [`CONCEPTS/PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md`](dossier://CONCEPTS/PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md), [`PRCT_DOSSIER_AND_ISO_TOMOGRAPHY.json`](dossier://methodologies/norms_methods/PRCT_DOSSIER_AND_ISO_TOMOGRAPHY.json) | Unified byte-level cocycle tomography, rational projectors, arbitrary-cardinality pressure, and domain witnesses across all four ISO standards. | Establishes `'P','R','C','T'` (`80,82,67,84`) $\\oplus \\mathtt{0x7F} =$ `'/', '-', '<', '+'`, arbitrary-cardinality zero-sum pressure $p_j = \\lvert K\\rvert z_j - \\sum_{k \\in K} z_k$ ($s_{\\mathrm{pin}} = z_{\\mathrm{pin}} + (p_j - p_{\\mathrm{pin}})/\\lvert K\\rvert = z_j$), rational projective split $z = Pz + Qz$ ($H(Pz)=0$), and domain witnesses `(1, 0, 2, 1, 10, 3)` across ISO 80000-2, X3D, STEP, and MathML. |",
        "| **`DELTA-20` (Group, Module & Topos Dissolution of Fixed Specimen Parameters)** | [`CONCEPTS/DTT_TOPOS_AUGMENTATION_AND_OPERATOR_DISSOLUTION_DOSSIER.md`](dossier://CONCEPTS/DTT_TOPOS_AUGMENTATION_AND_OPERATOR_DISSOLUTION_DOSSIER.md) | Hardcoded finite counts (`7, 8, 10, 120, 256`) and explicit floor/mod syntax can obscure the general algebra forcing them. | Replaces fixed constants with seven parameter-free laws: involution eigenspaces ($\\tau^2 = \\mathrm{id}$), cyclic shift-difference extensions $0 \\to \\ker H \\to \\mathbb{Z}^K \\xrightarrow{H} \\mathbb{Z} \\to 0$ with unique unit-span section $\\Phi(u)$, complementary matrix splits $B = m + d$, group-ring augmentation ideals $I(G)/I(G)^2 \\cong G$ with two-point puncture $\\nabla(r, f)$, symmetric/alternating tensor traces, index-two parity splits, and Schur memory coends $\\int_0^\\infty C e^{-Dt} C^T\\,\\mathrm{d}t = A - E$. |",
        "| **`DELTA-21` (Delta-Cancellation Identity & Provenance Typing)** | [`CONCEPTS/AT_REST_NON_CURVATURE_AND_SIGNIFICAND_WARDING_DOSSIER.md`](dossier://CONCEPTS/AT_REST_NON_CURVATURE_AND_SIGNIFICAND_WARDING_DOSSIER.md) | Carry additions $\\Gamma(m; u, v, h) = P(m; u, h) + P(m; v, h) - P(m; u+v, h)$ and $\\kappa(m; v, h) - \\kappa(m; v, \\sigma(u, h))$ were previously written separately without showing direct algebraic cancellation. | Proves $\\Gamma(m; u, v, h) = \\kappa(m; v, h) - \\kappa(m; v, \\sigma(u, h))$ identically (cancelling $\\kappa(m; u, h)$ without extraneous curvature charts), classifies residual placement (`PRIOR-COLLAPSE`, `NEXT-SCENE`, `PHASE-NUMERAL`), and tags every assertion with explicit provenance warrants. |",
        "| **`DELTA-22` (Intra-Slice Width-to-Amplitude Trajectory & Mutual-Exclusion Covers $W(r, n, k)$)** | [`CONCEPTS/SLICE_LIFECYCLE_OPENER_DEVOLVER_AND_MUTUAL_NOT_COVERS_DOSSIER.md`](dossier://CONCEPTS/SLICE_LIFECYCLE_OPENER_DEVOLVER_AND_MUTUAL_NOT_COVERS_DOSSIER.md) | Tracks the continuous transition of unit-span sections $\\Phi(m; u)$ across slice widths $m = 1..s+1$ and explains why every slice sum equals its own starting address. | Establishes the regime progression (`Impulse Opener` $\\to$ `Unit-Density Condensate` $\\to$ `Chiral Devolver` $\\to$ `Zero Tail`), five coupled opener-devolver pairs, opposite-category reversal co-annihilation $\\sum_{j=B(s)}^{B(s+1)-1} a(j) = s\\cdot 2^{s-1} = B(s)$, and mutual-exclusion covers $W(r, n, k)$ with Pascal transform $F(r, n, k) = \\sum_{j=0}^n \\binom{n}{j} W(r, j, k)$. |",
        "| **`DELTA-23` (Arbitrary Sub-Family Evaluation, $H$-Incidence Pair Reconstruction & Composed Ambiguity)** | [`CONCEPTS/H_INCIDENCE_PAIR_RECONSTRUCTION_MIXED_DEFECT_AND_AMBIGUITY_BOUNDARY_DOSSIER.md`](dossier://CONCEPTS/H_INCIDENCE_PAIR_RECONSTRUCTION_MIXED_DEFECT_AND_AMBIGUITY_BOUNDARY_DOSSIER.md) | Evaluates arbitrary observation subsets $J \\subseteq \\Omega$, reconstructs integer pairs without external bitwise primitives, and tracks two-stage ambiguity. | Establishes $H^T = Q K = S D K$ pair reconstruction ($Q(n,k) = \\lfloor n/k \\rfloor$ composed with $D(n,k) = [k \\mid n]$), division-free remainder recovery $\\sum_{j \\ne 0} \\Xi(u, v, v+j) = \\rho(v,h) - \\rho(u,h)$, composed two-stage ambiguity $B(R \\circ p, E)$, retained-row nullity $\\mathrm{rank}(B) - \\mathrm{rank}(B\\rvert_J)$, detector covariance $m p - c e = \\kappa$, and zero-eponym notation. |",
        "| **`DELTA-24` (Underscore `_` as Foundational Downward Subscript & Equilibrium Blank)** | [`UNDERSCORE/UNDERSCORE_DOSSIER.md`](dossier://UNDERSCORE/UNDERSCORE_DOSSIER.md) and [`OPERATORS/OP_20_UNDERSCORE_BLANK_AND_SUBSCRIPT_SUPERSCRIPT_DOSSIER.md`](dossier://OPERATORS/OP_20_UNDERSCORE_BLANK_AND_SUBSCRIPT_SUPERSCRIPT_DOSSIER.md) | Treating `_` purely as punctuation overlooked its structural role across subscript indexing, unfilled equilibrium blanks, and 7-bit ASCII weight symmetry. | Establishes `UNDERSCORE` (`FOUNDATIONAL-UNDERSCORE`) covering downward occurrence subscripting $x_1$, the 9-slot equilibrium blank `____`, and the exact complement `'_' ^ ' ' == 0x7F` decoding to `0x7F` vs. `0x00` (`'_' ^ '-' == 'r'`). |",
        "| **`DELTA-25` (Historical shorthand)** | [Terminology](dossier://CONCEPTS/SUBSTRATE_LOCAL_OUTSIDE_BLINDSPOT_AND_JARGON_CODEX_DOSSIER.md), [remainders](dossier://MOD/MOD_DOSSIER.md) | Substituting a name for a relationship can erase its conditions of use. | The [dictionary](dossier://MANUAL_JARGON_AND_COINAGE_DICTIONARY.md) lists J-01 through J-81. Recheck the mathematical distinction at the point of use. |",
        "| **`DELTA-26` (16 Binary Structural Limits & Five Spatial Notation Displacements)** | [`CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md`](dossier://CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md) | Formalized notation layout—adjacency, fraction bars, superscripts, subscripts, and masks—was treated as passive syntax rather than structural operators. | Maps all 16 `[8,4,4]` codewords (`0000..1111`, partitioned `1 + 3 + 4 + 4 + 3 + 1 = 16`) onto five spatial displacements: (1) adjacency `3x`, (2) fraction bar `Top/Bottom` uniting curvature and radius via $\\kappa = 1/R$, (3) upward superscript $x^1$, (4) downward subscript $x_1$, and (5) threshold operator masks along `142857 * 7 = 999999`. |",
        "| **`DELTA-27` (`PRESENTATION` as Foundational Pillar & Removal of Radial/Directional Graph Bias)** | [`PRESENTATION/PRESENTATION_DOSSIER.md`](dossier://PRESENTATION/PRESENTATION_DOSSIER.md) | Directional `out_deg`/`in_deg` citation graphs introduced artificial hub/source biases unrelated to intrinsic mathematical incidence. | Establishes `PRESENTATION` (`'P' ^ '/' == 0x7F`) proving directionality is dimensional across the five spatial displacements, and deconvolves radial, linear, curvature, sequential, and omitted-coordinate biases into **exact symmetric co-incidence $I(f, g) = I(g, f)$ ($I - I^T = 0$)**. |",
        "| **`DELTA-28` (16-Word Codeword Cascade, Arbitrary Subset Lattice & Interrogative Pillars)** | [`PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md`](dossier://PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md), `PRES_01..PRES_19` | Unified all five spatial displacements, bias deconvolution, arbitrary subset projection $J \\subseteq \\Omega$, the 16-word `[8,4,4]` cascade (`0000..1111`), and the 12 interrogative and frame-presentation sub-dossiers (`PRES_08..PRES_19`). | Connects the 16-word alliterative codeword index (`0000..1111`, with `4 ^ 11 = 15`, `1 ^ 7 = 6`, 7 stem seats summing to `52` in the shared `[7,3,3]` core and 9 framing seats summing to `68 = 'D'`) directly to formal interrogative closure across `11^2 = 121` pairs and `11^3 = 1331` triples. |",
        "| **`DELTA-29` (Arbitrary-Cardinality Mutual Constraint Satisfaction)** | [`Frame Presentations & Zero-Residual Mutual Constraint`](dossier://PRESENTATION/PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md) | Fixed-size container assumptions (`7z_i - sum z`) restricted observation families to modulus `7`. | Proves that a presentation family is an arbitrary-cardinality set of compatible frame projections whose De Morgan intersection $H(x; A) = \\bigcap_{a \\in A} R_a = K \\setminus \\bigcup_{a \\in A}(K \\setminus R_a)$ drives observational aliasing to `0` ($U = 0,\\; \\lvert D\\rvert = 0,\\; I - I^T = 0$) across any carrier size $\\lvert K\\rvert$. |",
        "| **`DELTA-30` (Single $G$-Valued Valuation $\\nu_G : \\mathcal P(U) \\to G$ & Overlap-Free Signed Contrast)** | `FOUNDATIONAL-R`, `CONCEPT-SCENE` | Cuts and signed contrasts across disparate carriers looked structurally unrelated. | Proves one $G$-valued additive valuation $\\nu_G : \\mathcal P(U) \\to G$ holds across every carrier: a cut is a single subset $S \\subseteq U$, a contrast profile is $(A, B)$ with $A \\cup B = U$, and $D_G(A, B) = \\nu_G(A) - \\nu_G(B) = \\nu_G(A \\setminus B) - \\nu_G(B \\setminus A)$ cancels shared overlap $A \\cap B$ automatically. |",
        "| **`DELTA-31` (Two-Column $H$-Incidence Pair Reconstruction $H^T = Q K = S D K$)** | [`CONCEPTS/H_INCIDENCE_PAIR_RECONSTRUCTION_MIXED_DEFECT_AND_AMBIGUITY_BOUNDARY_DOSSIER.md`](dossier://CONCEPTS/H_INCIDENCE_PAIR_RECONSTRUCTION_MIXED_DEFECT_AND_AMBIGUITY_BOUNDARY_DOSSIER.md) | Reconstructing pairs $(u, v)$ from bit projections previously relied on external `&` and `^` operators. | Dissolves `&` and `^` into section differences along $M(j) = 2^j\\mathbb{Z}$ via $H^T = Q K = S D K$ ($Q(n,k) = \\lfloor n/k \\rfloor$ composed with $D(n,k) = [k \\mid n]$), where $H(w, j) = H(j, u) + H(j, v) \\in \\{0, 1, 2\\}$ classifies mutual zeros (`0`), symmetric differences (`1`), and shared bits (`2`, carry $\\kappa_{j+1} = 1$). |",
        "| **`DELTA-32` (4-Point Mixed Defect $\\Xi(u, v, w)$ & Arbitrary-Cardinality Zero-Sum Pressure)** | [`Frame Presentations & Zero-Residual Mutual Constraint`](dossier://PRESENTATION/PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md), `OP-PERCENT` | Remainder differences required explicit `mod`, and gauge pressure previously assumed modulus `7`. | Proves $\\sum_{j \\ne 0} \\Xi(u, v, v+j) = \\rho(v,h) - \\rho(u,h)$ purely from floor differences without `mod`, and replaces fixed-`7` pressure with arbitrary-cardinality zero-sum pressure $p_j = \\lvert K\\rvert z_j - \\sum_{k \\in K} z_k = \\sum_{k \\in K}(z_j - z_k)$ ($s_{\\text{pin}} = z_{\\mathrm{pin}} + (p_j - p_{\\mathrm{pin}})/\\lvert K\\rvert = z_j$). |",
        "| **`DELTA-33` (All-Neighbor Fiber Field & Three-Way Product Box Partition)** | `CONCEPT-SCENE`, `CONCEPT-EQUIPOISE` | Pairwise impossible pairs $N(R)$ were not yet cleanly separated from higher-arity multi-way join residuals. | Partitions the Cartesian product box $\\mathrm{Box}(R) = \\prod_i O_i(R)$ into three disjoint strata—attained states $R$, higher-arity join residuals $J_{\\mathcal F}(R) \\setminus R$, and pairwise impossible combinations $N(R)$—and sharpens the negative/zero/scope classification. |",
        "| **`DELTA-34` (Composed Ambiguity Boundary $B(R \\circ p, E)$ & Retained-Row Nullity)** | [`CONCEPTS/H_INCIDENCE_PAIR_RECONSTRUCTION_MIXED_DEFECT_AND_AMBIGUITY_BOUNDARY_DOSSIER.md`](dossier://CONCEPTS/H_INCIDENCE_PAIR_RECONSTRUCTION_MIXED_DEFECT_AND_AMBIGUITY_BOUNDARY_DOSSIER.md) | Tracking how indistinguishability propagates across two-stage pipelines $R \\circ p$ and how retained observations $J$ pin $\\ker C = \\mathrm{im}\\,B$. | Establishes $B(R \\circ p, E) = \\exists_R(B(p, E)) \\cup (\\exists_R(\\forall_p(E)) \\cap \\exists_R(\\forall_p(\\neg E)))$, exact retained-row nullity $\\mathrm{rank}(B) - \\mathrm{rank}(B\\rvert_J)$, and opposite-endpoint difference $\\Delta Y = B^+(J; p, d) - B^-(\\neg J; p, d)$. |",
        "| **`DELTA-35` (Group-Ring Puncture & Causal Memory Coends)** | [`methodologies/norms_methods/RELATIONAL_NORMALIZATION.md`](dossier://methodologies/norms_methods/RELATIONAL_NORMALIZATION.md) | Finite-difference residuals and continuous-time memory integrals needed a unified algebraic representation. | Establishes group-ring puncture $\\nabla(r, f)$, complementary split $B = m + d$, zero-boundary tensor traces, and causal memory coend $\\int_0^\\infty C e^{-Dt} C^T\\,\\mathrm{d}t = A - E$. |",
        "| **`DELTA-36` (`OFFSET`: Iterated Offset Relation, Reversal Cancellation & Zero-Discrepancy Interpathways)** | [`OFFSET/OFFSET_DOSSIER.md`](dossier://OFFSET/OFFSET_DOSSIER.md) | Established `OFFSET` (`FOUNDATIONAL-OFFSET`) to formalize relative displacement pairs $(x, d)$ independent of fixed origin. | Proves iterated offsets form the set relation $R(\\mathrm{set}; m, b) = \\{(x, d, \\Sigma(x, d), \\Delta(x, d))\\}$ with $-\\sum_{j \\ne 0} \\Xi(u, v, v+j) = \\rho(m; u, h) - \\rho(m; v, h)$; forward/reverse involution $\\tau(x, d) = (x+d, -d)$ cancels directional discrepancy ($D(J; P) = \\varnothing$, $P \\circ P = P$) for non-integer slopes $b d / m \\notin \\mathbb{Z}$; and operational transforms form the unique interpathways where $R(T, O; x) = 0$. |",
        "| **`DELTA-37` (`ORDER`: 11 Relational Evaluation Rules, 6 Timing Laws & Multi-Bound Co-Governance)** | [`ORDER/ORDER_DOSSIER.md`](dossier://ORDER/ORDER_DOSSIER.md), [`PRESENTATION/PRES_10_PRESENCE_AND_ORDER_WHEN_DOSSIER.md`](dossier://PRESENTATION/PRES_10_PRESENCE_AND_ORDER_WHEN_DOSSIER.md) | Classical `PEMDAS` order-of-operations rules fail when bounded integer floor division ($b\\lfloor x/m\\rfloor \\ne \\lfloor bx/m\\rfloor$), non-commuting joins, and memory coends appear. | Establishes 11 evaluation rules (domain/pinning before comparison, `{3,6,9}` grouping seams, vertical power/subscript precedence, tighter implicit adjacency `3x`, fraction-bar reciprocity $\\kappa R = 1$, floor-scaling carries, binary carry/complement splits, join-vs-filter order, trichotomy, self-consistency, interpathways) and 6 timing/conservation laws, proving `ORDER` requires co-governance with `PRESENTATION`, `BOUND`, `OFFSET`, `VINCULUM`, and `NOMINAL`. |",
        "| **`DELTA-38` (`VINCULUM`: Fourfold Unification at the Vertex of `V`)** | [`VINCULUM/VINCULUM_DOSSIER.md`](dossier://VINCULUM/VINCULUM_DOSSIER.md), [`LAT-V`](dossier://FIELDS/05_NOTATION/LAT_V_DOSSIER.md), [`PRESENTATION/PRES_02_SPATIAL_LINE_TOP_BOTTOM_AND_KAPPA_R_DOSSIER.md`](dossier://PRESENTATION/PRES_02_SPATIAL_LINE_TOP_BOTTOM_AND_KAPPA_R_DOSSIER.md) | Unified the geometric apex of `V` across arithmetic, typography, and singular control boundaries. | Proves the converging bottom vertex of `\\` ($dv < 0$) and `/` ($dv > 0$) maps onto: (1) the 0D radix dot `.` (`'.' ^ 'Q' == 0x7F`) and floor quotient $\\lfloor b x / m \\rfloor$, (2) the downward subscript seat `_` (`'_' ^ ' ' == 0x7F`), (3) the $dv = 0$ scale-invariant valley in `magnetic_absolute_scale_return` ($\\lvert K\\rvert=81$, 27 valley states), and (4) the horizontal vinculum fraction/radical bar (`'V' ^ ')' == 0x7F`, `'W' ^ '(' == 0x7F`, `'V' ^ '/' == 'y'`). |",
        "| **`DELTA-39` (Deconvolution of Antidiagonal Serialization Bias Into Four Co-Equal Window Directions)** | [`NOMINAL/NOMINAL_DOSSIER.md`](dossier://NOMINAL/NOMINAL_DOSSIER.md), [`PRESENTATION/PRES_06_FIVE_MASKED_BIASES_DECONVOLUTION_DOSSIER.md`](dossier://PRESENTATION/PRES_06_FIVE_MASKED_BIASES_DECONVOLUTION_DOSSIER.md), [`ORDER/ORDER_DOSSIER.md`](dossier://ORDER/ORDER_DOSSIER.md) | Privileging antidiagonal slices $s = n + k$ reflected a 1D serialization bias when enumerating a 2D array. | Proves `OneObjectWindow(m, b)` holds symmetrically across all four parallel directions (`Row n`, `Column k`, constant-offset main diagonal $d = k - n$, and antidiagonal $s = n + k$): for every step $d$, $\\Delta(m, b; x, d) = q(m, b; d) + c(m, b; x, d) \\in \\{q(d), q(d)+1\\}$ has zero centered sum $\\sum_x (m\\Delta(x, d) - bd) = 0$, matching antidiagonal $-c$ complements $\\Sigma(m, b; n, s-n) = q(m, b; s) - c(m, b; n, s-n)$. |",
        "| **`DELTA-40` (`NOMINAL`: Equilibrium Form & Four-Direction Offset Balance)** | [`NOMINAL/NOMINAL_DOSSIER.md`](dossier://NOMINAL/NOMINAL_DOSSIER.md) | Separating standing conservation identities (`lhs - rhs = 0`) from step-indexed transitions ($x_{t+1} = T(x_t)$). | Proves zero centered discrepancy both for **every individual offset $d$** ($\\sum_x (m\\Delta(x,d)-bd)=0$, $\\sum_h \\Omega=0$, $\\sum_h \\Gamma=0$, $\\Delta(x,d)+\\Delta(x+d,-d)=0$) and **across all offsets $\\{d\\}$ jointly** ($\\sum_j p_j = 0$). |",
        "| **`DELTA-41` (`Theorem 4096-I` — All 4096 Linear `[7,4,3]` $H$-Sections & Unique Equivariant $q_{\\mathrm{sec}}$)** | [`CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md`](dossier://CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md), [`METHODS.md`](dossier://METHODS.md) | Reconciled nonlinear weight-1 syndrome leaders $e_{\\min}$ (which exhibit 21 Fano-line coboundary defects) with linear sections $s : \\mathbb{F}_2^3 \\hookrightarrow \\mathbb{F}_2^7$. | Exhaustively verifies all $16^3 = 4096$ linear $H$-sections (`0` additive carry defects), showing cyclic difference equivariance $M(s(u)) = s(A(u))$ isolates the **unique** weight-4 section $q_{\\mathrm{sec}}$ (`0x00, 0x72, 0x65, 0x17, 0x4B, 0x39, 0x2E, 0x5C`), splitting the 64 even-weight words as $E = S \\oplus Q$ (`64 = 8 x 8`). |",
        "| **`DELTA-42` (`Theorem 4096-II` — 12-Axis Formal Concept Lattice, `2048 + 2048` Split & Duquenne–Guigues Basis)** | [`CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md`](dossier://CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md), `IMPLICATION_4096_AND_COMPLETION_CERTIFICATE.json` | Connected every dossier's 12-row specification table to a complete Boolean attribute lattice over all 139 roles. | Proves Observation 1 never suffices alone across all 33 domains (`A7 = 0` universally), splitting the $2^{12} = 4096$ attribute subsets into a `2048`-subset attained half-cube (`A7 = 0`, apex `0xF7F`) and `2048` globally excluded subsets (`A7 = 1`), characterized by an exact canonical Duquenne–Guigues implication basis. |",
        "| **`DELTA-43` (`Theorems 4096-III & IV` — `[8,4,4]` Coset-Byte Arena, 3-Lens Idempotence & Core-64 Pairs)** | [`CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md`](dossier://CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md) | Unified `[8,4,4]` cosets, 3-stage Boolean filter cascades, and printable Core-ASCII symbol pairs at `4096`. | Establishes `16 x 256 = 4096` `[8,4,4]` coset-byte incidences (`1 + 14 + 1` weights), `16^3 = 4096` 3-lens benches $(L_1, L_2, L_3)$ (`784` idempotent triples vs. `3312` shifted triples), and `64 x 64 = 4096` Core-ASCII (`0x20..0x5F`) pairs (`64` equal + `64` `0x7F` complements + `3968` non-zero XOR shifts). |",
        "| **`DELTA-44` (Distinct Negative/Boundary Typing & Three-Chart `[7,4,3]` Reconciliation)** | All role dossiers §4, [`NUMERALS/00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md`](dossier://NUMERALS/00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md) | Separated fixed 7-bit register flips `0x7F ^ c` from carrier-relative exclusions $K \\setminus H(x; a)$ and unified three `[7,4,3]` parity conventions. | Maintains the 7-way negative/zero/boundary classification (excluded states, unresolved aliases, impossible joint pairs, balanced zero, omitted kernel residual, joint exclusion/out-of-domain, and finite-domain scope guard), reconciles Standard `1..7`, Workspace `(0x55,0x66,0x78)`, and Cyclic `(0x17,0x2D,0x4B)` around `{0,25,45,52,75,82,102,127}`, and exhibits the `[15,11,3]` 10-bit scope counterexample (`syn = 13 -> 4096 >= 1024`). |",
        "| **`DELTA-45` (`Theorem 4096-V` — Period Lock `lcm(3,4,6)=12`, Die Petrie Equator & `280/d` Fourier Unblinder)** | [`CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md`](dossier://CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md) | Gave a concrete 3D realization of $10^k \\bmod 7$ and removed Midy's half-period DFT cancellation on `142857`. | Proves `[7,4,3] <-> [8,4,4] <-> [10,6,4]` periods lock at `lcm(3,4,6) = 12` ($2^{12} = 4096$), maps `(1,3,2,6,4,5)` to the equatorial Petrie hexagon of a standard 6-sided die ($f + f_{\\mathrm{opp}} = 7$), proves `{1,2,4,5,7,8}` hits all five non-3-divisible differences `{1,2,4,5,7}`, and proves $280/d = (280,70,140,35,56,40)$ restores masked Fourier modes $k = 2, 4$. |",
        "| **`DELTA-46` (Basis-Relative Parent Symmetry in $H^T = Q K = S D K$ & Cubic Glue $W = (U^3 - U)/24$)** | [`Q/Q_DOSSIER.md`](dossier://Q/Q_DOSSIER.md), [`CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md`](dossier://CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md) | Eliminated arbitrary parent-vs-child hierarchy claims between the floor-quotient staircase ($Q$) and the dyadic tower contrast ($K$). | Proves $Q = H^T K^{-1}$ and $K = Q^{-1} H^T$ exchange parent/child direction under unimodular change of basis, and proves $U^3 = U + 24W$ with integer tetrahedral glue $W = (U^3 - U)/24 \\in \\mathbb{Z}_{\\ge 0}$ for all odd $U \\ge 1$. |",
        "| **`DELTA-47` (Centered Discrete Green's Kernel $G(s)^{-1} = L_D$ & Affine Run Lever $Z - C = W - M$)** | [`CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md`](dossier://CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md) | Connected interior tent covariance of slice partitions with Dirichlet second-difference Laplacians and affine step compositions. | Proves $G(s)_{r,h} = \\min(r,h)(s - \\max(r,h))/s$ has exact tridiagonal inverse $L_D = \\mathrm{tridiag}(-1, 2, -1)$ on $1..s-1$, and proves $W x_L = M x_0 + C$ with unit-fixed lever conservation $Z - C = W - M$. |",
        "| **`DELTA-48` (First-Principles Intuition, Worked Witness Tables & Portable Relative Verification)** | [`README.md`](dossier://README.md), [`METHODS.md`](dossier://METHODS.md), `completion_of_understanding.py` | Replaced boilerplate text and raw working telemetry with checkable witness tables, clear intuition, and self-check worked answers. | Maintains unique per-role insights and 2026 motivation across all `139` roles, concrete hand-checkable witness micro-tables (`Reference State`, `Unresolved Alias`, `Excluded State`), clean 5-section dossier structure, balanced delimiters, and 0 broken links across all active Markdown files. |",
        "| **`DELTA-49` (Parameter-Free Continuum Synthesis & Plain-English De-Jargonization)** | [`CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md`](dossier://CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md), `general_mathematics_continuum.py` | Replaced fixed specimen parameters (`4096`, `(7,10)`, `144`) as primary definitions and stripped opaque insider shorthand from reader-facing exposition. | Establishes `(7,10)`, `PG(2,2)`, `[8,4,4]`, and `4096` explicitly as **finite worked test specimens** inside general parameter-free theorems over unbounded Euclidean rings, arbitrary semigroups, monotone-mask Fourier ranks, Schreier cocycles, Duhamel zippers, Bockstein $p$-torsion, $PG(r-1,q)$ projectors, de Boor divided differences, and multiply-free hardware contraction. |",
        "| **`DELTA-50` (Five-Archetype Scene Null-Place Partition `1+1+4+16+11=33` & Four-Regime Greek Partition `4+2+8+7=21`)** | [`CONCEPTS/SCENE_DOSSIER.md`](dossier://CONCEPTS/SCENE_DOSSIER.md), [`CONCEPTS/PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md`](dossier://CONCEPTS/PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md), `role_coordinates_and_null_places.py` | Uniform prose templates obscured genuine vanishing-set (`= 0`) differences across the `33` scenes and `21` typed Greek operations. | Partitions all `33` scenes into **Five Null-Place Archetypes** (`I: 1` `E=0`, `II: 1` `\\|N(R)\\|=0`, `III: 4` `U_min > 0` uniform bundle, `IV: 16` `U_min = 0 < U_max` mixed regular/singular stratum, `V: 11` `\\|H(Omega)\\| > 1` gauge/singularity), partitions all `21` Greek operations into **Four Regimes** (`G1: 4`, `G2: 2`, `G3: 8`, `G4: 7`), and proves single-null contingency cells ($U_2=0$ or $E_{12}=0$) force `xor_gap = 1` via Lagrange's theorem on $\\mathbb{F}_2^2$. |",
        "| **`DELTA-51` (Ten-Pillar Continuum Synthesis: Complement-Transfer, Seam Carries, Non-Von-Neumann `1.000x` Streams, `GF(8)` Dual-Moment ALU & Dispersive-Gravitational/2-Jet/SI/Bose–Fermi QEC)** | [`CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md`](dossier://CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md), [`CONCEPTS/EQUIPOISE_DOSSIER.md`](dossier://CONCEPTS/EQUIPOISE_DOSSIER.md), [`demonstrators/README.md`](dossier://demonstrators/README.md) | Connected `2`-adic complementation, seam carries, self-pinned `[8,4,4]` byte streams, table-free $\\mathrm{GF}(8)$ dual-moment ALUs, centered Dirichlet Green's unit-trace inverse, and dispersive-gravitational/2-jet/SI/quantum-stabilizer tomography in exact rational/integer arithmetic. | Establishes **Pillars 5 & 8–10**: centered discrete Dirichlet Green's kernel $C(s)^2 = \\frac{s}{2}T(s)$ ($\\operatorname{tr}(T_+(s)^{-1}) = 1$), `2`-adic Complement-Transfer $n(z) = -1 - z$, All-Splits Seam-Carry $\\Delta_r = \\Delta_a + \\Delta_b + \\mu_a \\eta + \\mu_b \\xi$ (`10,701 / 11,098` cuts led by $\\mu_b \\xi$), `1.000x` `[8,4,4]` `EpochInverse` stream carrier (`O(1)` 2-byte page random access), table-free $\\mathrm{GF}(8)\\times\\mathrm{GF}(8)$ dual-moment bijection & zero-loop popcount, Voyager `16.022 h` endpoint split & $(\\partial_\\omega - \\omega^{-1})$ column separation, curved-chart 2-jet acceleration inversion $a = J^{-1}(b - K[J^{-1}w, J^{-1}w])$ & two-plane lens curl $A - A^T = b[U_2, U_1]$, 7-axis SI $\\hbar$-elimination, and infinite-Fock Bose–Fermi syndrome equivalence $\\Pr_B(Hn\\equiv s) = \\Pr_F(H\\varepsilon\\equiv s)$. |",
        "| **`DELTA-52` (Five-Level Complements, Non-Commuting Evaluation Order & Minimal Sufficient Interfaces)** | [`CONCEPTS/SCENE_DOSSIER.md`](dossier://CONCEPTS/SCENE_DOSSIER.md), [`ORDER/ORDER_DOSSIER.md`](dossier://ORDER/ORDER_DOSSIER.md), [`METHODS.md`](dossier://METHODS.md) | Omitting non-commuting evaluation order or leaving minimal interface pin counts implicit obscures reconstruction bounds. | Separates **five distinct complement operations** (`0x7F ^ c`, `(2^w-1) ^ x`, $K \\setminus H(x; J)$, $N(R) = (I_1 \\times I_2) \\setminus A(R)$, and $\\lfloor x \\rfloor + (-\\lfloor -x \\rfloor)$) and states explicit non-commuting evaluation order and minimal port/pin counts across demonstrators and roles. |",
        "| **`DELTA-53` (Field-of-Fields Architecture: Eight Corpus-Warranted Functionality Fields, Scientific Case Laws & Common `LingCode`)** | [`FIELDS/README.md`](dossier://FIELDS/README.md), `FIELDS/01..08/`, [`01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md`](dossier://FIELDS/07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md), `methodologies/functionality_fields_topos_data.py` | Separating symbols into orthographic `Latin` vs. `Greek` folders (or letting Physics sub-chapters crowd out peer mathematical domains) split apart co-present coordinates and obscured cross-disciplinary case/notation calibration. | Organizes the corpus across **8 peer Functionality Fields** (`01_RELATIONS`, `02_LOGIC_AND_COMPOSITION`, `03_ARITHMETIC`, `04_NUMERALS_AND_CODES`, `05_NOTATION`, `06_DESCRIPTION`, `07_LINGCODE`, `08_PHYSICS`; partitioning `6+2+0+0+2+2+1+20 = 33` scenes and `1+4+11+3+0+2+0+0 = 21` ops) right-scoped by `[7,4,3]` `(1, 7, 7, 1)` `c ^ 0x7F` partnerships + `[8,4,4]` parity lift, Singer Vieta Galois trace (`= 32`), SI `ms/Ms/m s/M s` case-space squares, `6 + 2 + 5 + 2 + 1 = 16` cross-script case-center partition, `30` lowercase Greek codeword pairs (`4 K_4 + 1 K_3 + 3 K_2 = 25`), and Common `LingCode` (`4,309` occurrences across `59` fields + bijective 6-lane continuous readhead). |",
        "| **`DELTA-54` (Disjoint 20-Term Mathematical Vocabulary & Atlas Witness Verification)** | [`METHODS.md`](dossier://METHODS.md), [`CONCEPTS/SCENE_DOSSIER.md`](dossier://CONCEPTS/SCENE_DOSSIER.md), [`PRESENTATION/PRESENTATION_DOSSIER.md`](dossier://PRESENTATION/PRESENTATION_DOSSIER.md), [`methodologies/word_implication_scene_immune.py`](dossier://methodologies/word_implication_scene_immune.py) | Closely related terms (`remainder, residual, difference, cocycle, offset, gap`; `scene, occurrence, reading, presentation`) need strictly disjoint formulas. | Establishes the **20-Term Disjoint Mathematical Vocabulary Table** and automated witness verification matching every role dossier's counts ($U, E, \\lvert N(R)\\rvert, \\lvert H(\\Omega)\\rvert$) against `IMPLICATIVE_DOSSIER_ATLAS.json` alongside symmetric 2D co-incidence ($I - I^T = 0$). |",
        "| **`DELTA-55` (Pillar 11 & 16-Demonstrator Expansion: Non-Abelian Gauge Holonomy, Sparse Cographic Cut-Distance $\\lambda(G)$, Complement-Polarized Horn Closure, Projective Möbius, Tropical Fixpoints & Chiral Turyn Golay `[24,12,8]`)** | [`CONCEPTS/PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md`](dossier://CONCEPTS/PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md), [`CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md`](dossier://CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md), [`demonstrators/README.md`](dossier://demonstrators/README.md), `general_mathematics_continuum.py` | Extended `(P, R, C, T)` beyond abelian linear codes and single-polarity intersection closures to non-abelian gauge graphs, parity-exact relational closure, projective/tropical root-finding, and `[24,12,8]` Golay lifting. | Establishes **Pillar 11** and **3 new standalone demonstrators (`13 -> 16`)**: sparse cographic cut-distance $d_{\\min}(\\ker_{\\mathbb{Q}} C_{\\mathrm{fund}}) = \\lambda(G)$ fault decoding (`0` $L^2$ smearing) & float-free Cayley $\\mathrm{SO}(3,\\mathbb{Q})$ abelian-blind loop holonomy + alternate-tree matrix fault repair; complement-polarized zero-hallucination Horn closure $\\iota(x)=(x,\\mathbf{1}_n\\oplus x)$ (`28`/`36` $\\to$ `0` hallucinations), lossless-join split-view repair & $2\\times 2$ Berkson minor ($\\Delta = \\det H$); 1-step 3-trial $\\mathrm{PGL}_2(\\mathbb{Q})$ Möbius cross-ratio, tropical $(\\min,+)$ convex-hull tie creases, schedule-confluent Knaster–Tarski cyclic fixpoint (`16,704 -> 1`), Asymmetric Operator Equipoise, apposed remainders $V(x)+V_{\\mathrm{app}}(x)=x$, and Chiral Turyn Extended Binary Golay `[24,12,8]` (`4,096 = 2,325 + 1,771`, `759` octads) + `8/8` pin-localized $C_{\\mathrm{pin}}^2 = -I_{256}$. |",
        "| **`DELTA-56` (De-Centered Multi-Chart/Model Laws, Rectangular Casorati BBP + Dual-Plane `FD` Demonstrator #17, Clean-Room Sync Gate & Benchmarks)** | [`CONCEPTS/SCENE_DOSSIER.md`](dossier://CONCEPTS/SCENE_DOSSIER.md), [`ARCHITECTURE_AND_BIDIRECTIONAL_SYNC.md`](dossier://ARCHITECTURE_AND_BIDIRECTIONAL_SYNC.md), [`ECOSYSTEM_OUTREACH_AND_PR_PLAYBOOK.md`](dossier://ECOSYSTEM_OUTREACH_AND_PR_PLAYBOOK.md), [`demonstrators/spiked_casorati_svd_and_fd_epoch_sieve.py`](dossier://demonstrators/spiked_casorati_svd_and_fd_epoch_sieve.py), [`benchmarks/README.md`](dossier://benchmarks/README.md) | Removed residual single-plane (`x^3+x+1`), single-radix (`b=2` vs `b=10`), single-model (`free` vs `conserved`), composite-modulus complement, and square-matrix (`M=N`) centrality biases while adding bidirectional post-release verification, visual SVG diagrams, zero-setup notebooks, and reference benchmarks. | Establishes (1) the all-odd-prime orbit quadratic-character law $\\chi(a b^j) = \\chi(a)(-1)^{H j}$ across co-equal `[7,4,3]` planes $A=\\{1,2,4\\}, B=\\{3,5,6\\}$ (`42 = 21 + 21`, Betti `(1,8,0)`), (2) `7`-port `14`-parity `77 / 140 / 168` free-vs.-conserved arbitrage (`792 / 1,232` uniform frequency per reading), (3) composite readout-complement kernel $K_N$ & unitary $\\operatorname{Re}(s)=1/2$ local-factor separation, (4) rectangular Casorati BBP spike decomposition $\\eta_{\\mathrm{GD}}(y)^2 = \\theta_{\\mathrm{spike}}(y)^2 c_U^2 c_V^2 = (y^2-\\lambda_+^2)(y^2-\\lambda_-^2)/y^2$ + endian-independent dual-plane `FD` closure (`16 -> 17` demonstrators), and (5) clean-room stranger-export (`E1-E7` + `M6/M9/M10`) & 10-domain benchmark suites. |",
        "| **`DELTA-57` (Pillar 12 & Demonstrator #18: Prime Constants, Dedekind–Kummer `PrimeIdeal` Splitting, Euler-Mass Peeling & Torus Lenses)** | [`demonstrators/prime_constants_lenses_and_ideal_splitting.py`](dossier://demonstrators/prime_constants_lenses_and_ideal_splitting.py), [`FIELDS/03_ARITHMETIC/LAT_P_DOSSIER.md`](dossier://FIELDS/03_ARITHMETIC/LAT_P_DOSSIER.md), [`FIELDS/02_LOGIC_AND_COMPOSITION/LAT_B_DOSSIER.md`](dossier://FIELDS/02_LOGIC_AND_COMPOSITION/LAT_B_DOSSIER.md), [`CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md`](dossier://CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md) | Disambiguated prime constants across number-field ideal splitting, cyclotomic factor walls, 5-prime decimal monoids, unit-group order censuses, and quadratic-form torus lenses without designating any single view as a primary source. | Establishes **Pillar 12** and **Demonstrator #18**: Dedekind–Kummer `PrimeIdeal` splitting with Kummer's valuation reagent $\\beta_i$, Dedekind's 1878 cubic $x^3+x^2-2x+8$ at essential index divisor $p=2$ (`2Z_K = p_1 p_2 p_3`), closed-form $v_p(\\Phi_n(b))$ & Zsigmondy's 5 exceptions, unique top-prime peeling inverse of Euler's reciprocal mass $M(S)=\\prod\\frac{p}{p-1}$ (`37037/17280 -> (3,7,11,13,37)`), universal unit-order census $T(n,k)$ & Prime-Delta $D(p,k)$, five $D=3$ locks, Cornacchia $169x^2+9y^2=p$ + torus unitarity $\\frac{169}{160}-\\frac{9}{160}=1$, and parity rank ladder (`Rank-2 -> [7,4,3] -> [8,4,4]`) + $p=17$ cross-polytope sphere alignment. |",
        "| **`DELTA-58` (Collatz Structural Determination Laws 9–11 & Denjoy–Koksma `10,444,046`, Physical `[7,4,3]` Deck Instrument #19 & Per-File Standalone Gate `E6`)** | [`demonstrators/collatz_seam_carry_and_horizon_bit.py`](dossier://demonstrators/collatz_seam_carry_and_horizon_bit.py), [`demonstrators/presentation_deck_hamming_instrument.py`](dossier://demonstrators/presentation_deck_hamming_instrument.py), [`PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md`](dossier://PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md), [`methodologies/cleanroom_and_sync_gate.py`](dossier://methodologies/cleanroom_and_sync_gate.py) | Unified the full structural Collatz determination & $3x+q$ falsification laboratory, wired the physical `[7,4,3]` presentation-deck instrument deterministically into `PRESENTATION/`, and proved per-file standalone executability alongside GitHub repo sync. | Establishes (1) complement-product contraction $M(r)M(\\bar{r})=3^L<4^L$, all-length analytic $k=1,2$ cycle exclusions across $\\mathbb{Z}$, six-way single-scene equipoise collapse, Law 9 time-indexed equipoise, Law 10 2-adic deposit carry-tower fault (`+27` vs `-5` at $j=5$: `(3,0,2)` vs `(3,1,1)`), Law 11 / Theorem M zero-winding $\\Delta_q = q\\Delta_1 - \\mu\\lfloor qu/W\\rfloor$ (`1100` fails for every odd $q\\ge 7$ coprime to $6$; `3x+5` `13` failures), 47-odd-run lower bound, and sharp Denjoy–Koksma negative cycle bound $L \\le 10{,}444{,}046$ (conditional on $\\lvert x\\rvert \\le 2^{40}$; unconditional closure above $2^{40}$ open); (2) **Demonstrator #19** (`16 x 8` tiling, `0x7F` `16 -> 8` fold, `256/256` XOR vs `88/256` AND codeword closure, Fano delimiter line `[ , ]`); and (3) **Gate `E6`** executing all `19/19` demonstrators alone in empty temp directories with zero sibling files. |",
        "",
        "---",
        "",
        "## 2. Overarching Mathematical Principles Synthesized Across All 58 Deltas",
        "",
        "1. **Universal Bitwise Complement & Five-Level Negation Typing**: Every 7-bit ASCII operator, digit, and uppercase letter pairs cleanly under `0x7F ^ c` (`'9:;<=>' ^ 0x7F = 'FEDCBA'`, `'P R C T' ^ 0x7F = '/ - < +'`, `'.' ^ 'Q' = 0x7F`, `'_' ^ ' ' = 0x7F`, `'-' ^ 'R' = 0x7F`, `'*' ^ 'U' = 0x7F`, `'^' ^ '!' = 0x7F`, `',' ^ 'S' = 0x7F`, `'%' ^ 'Z' = 0x7F`, `'/' ^ 'P' = 0x7F`, `'+' ^ 'T' = 0x7F`, `'&' ^ 'Y' = 0x7F`, `'?' ^ '@' = 0x7F`, `'0'..'9' ^ 0x7F = 'O'..'F'`), while strictly distinguishing `0x7F ^ c` from width-$w$ wall flips `(2^w-1) ^ x`, carrier exclusions $K \\setminus H(x; J)$, forbidden marginal pairs $N(R)$, and floor/ceiling section swaps.",
        "2. **Exact Affine Distinguishability Conservation**: Across every finite domain $K$ and observation subset $J$, unresolved aliases $U(x; J) = |H(x; J)| - |H(\\Omega; x)|$ and excluded states $E(x; J) = |K| - |H(x; J)|$ satisfy $U(x; J) + E(x; J) = M(x)$ and $(D_{\\text{empty}} - D_{\\text{full}})\\,U(x; J) = (D(J; x) - D_{\\text{full}}(x))\\,M(x)$, with an explicit $(U, M) = (0, 0)$ boundary guard when $|H(\\Omega; x)| = |K|$.",
        "3. **Five-Archetype Scene Partition (`1 + 1 + 4 + 16 + 11 = 33`) & Four Greek Regimes (`4 + 2 + 8 + 7 = 21`)**: Vanishing invariants (`E = 0`, `|N(R)| = 0`, `U = 0`, `|H(Omega)| = 1` vs. `|H(Omega)| > 1`) partition all 33 verified domains and 21 Greek operations into exact non-overlapping structural regimes.",
        "4. **Projector–Residual & Bilinear-Carry Identities**: $x = s(q(x)) + (x - s(q(x)))$, $x + y = (x \\oplus y) + 2(x \\mathbin{\\&} y)$, $P(x)P(y) = P(x \\oplus y)P(x \\mathbin{\\&} y)^2$, and $\\Delta F = C\\Delta E + E\\Delta C + \\Delta C\\Delta E - \\Delta S$ track finite increments without dropping cross-terms or discarded fibers.",
        "5. **Joint Verification & Linear Annihilators ($C \\cdot E = 0$)**: Explicit availability relations, intersection of compatible fibers across complementary observations, and Gaussian annihilators $\\ker C = \\mathrm{im}\\,E$ certify when a target quantity is uniquely determined vs. when gauge freedom survives.",
        "6. **Numerals & Indexing as Structural Dilators**: Numerals dilate slice scales ($2^s, L(s), B(s)$), signed phase cuts ($D(h) = 2A(h) - N$), gap-shift embeddings ($V(m, B; x) = x + \\beta(m, B; x)$ across `{3, 6, 9}` cuts), carry orbits, and unimodular incidence matrices ($|\\det H_{16}| = 1$).",
        "7. **Equilibrium Across Code Towers, Run Couples & Spinodal Flow**: Centered displays $E(h) = m y(h) - d$ ($\\sum E(h) = 0$), mutually constraining observation families $\\operatorname{Eqp}_{(O,E)}$, Zero-Net-Mass Affine Run Couples ($\\sum_v \\mu(v) = 0$, $\\sum_v C(v) = L \\cdot 4^{L-1}$, $\\Delta = u - v = 0 \\iff C = \\mu u$), and Cahn–Hilliard curvature cancellation $V_{\\mathrm{stat}}(\\lambda)/\\tau_{\\mathrm{amp}}(\\lambda) = \\gamma\\theta\\lambda$ unite discrete coding, arithmetic dynamics, and continuum thermodynamics.",
        "8. **Four International Technical Standards & `PRCT` Contingency Tomography**: MathML (`ISO/IEC 40314`), mathematical typography (`ISO 80000-2`), 3D scene-graph instancing and illumination (`ISO/IEC 19775`), CAD boundary representation (`ISO 10303`), 4-cell disagreement-signature contingency tables, and witnesses `(1, 0, 2, 1, 10, 3)` pin missing hypotheses cleanly.",
        "9. **Twelve-Pillar Parameter-Free Continuum Foundations**: Every finite specimen (`(7,10)`, `PG(2,2)`, `[8,4,4]`, `4096`) sits inside **twelve** parameter-free theorems spanning Euclidean domains, 5-field Sylvester semigroups, Schreier cocycles & Duhamel zippers, Bockstein $p$-torsion & $PG(r-1,q)$, centered discrete Dirichlet Green's unit-trace inverse, de Boor divided differences & dynamic Schur separation, multiply-free $\\mathrm{GF}(2^3)$ hardware, `PRCT` tomography, `2`-adic Complement-Transfer / All-Splits Seam Carries / Laws 9–11 & Denjoy–Koksma certificates, Non-Von-Neumann `1.000x` `[8,4,4]` streams & table-free $\\mathrm{GF}(8)$ dual-moment ALUs, dispersive-gravitational/2-jet/rectangular-BBP/SI/Bose–Fermi QEC, non-abelian gauge holonomy / sparse cographic $\\lambda(G)$ / complement-polarized Horn / $\\mathrm{PGL}_2(\\mathbb{Q})$ Möbius / Chiral Turyn Golay `[24,12,8]`, and Dedekind–Kummer prime-ideal splitting / Euler-mass peeling / torus lenses.",
        "10. **Step Transitions vs. Conservation Identities**: Local state transitions ($x_{t+1} = T(x_t)$) remain distinct from whole-domain conservation identities (`lhs - rhs = 0`, `I - I^T = 0`).",
        "",
    ]
    num_duel3_mod.write_relativized_md(
        dossiers_root / "CROSS_DOSSIER_SYNTHESIS_AND_EVOLUTION_LEDGER.md",
        "\n".join(synthesis_md),
        dossiers_root,
    )

    return op_index_rows, concept_index_rows, foundational_rows, numeral_index_rows, presentation_suite_rows
