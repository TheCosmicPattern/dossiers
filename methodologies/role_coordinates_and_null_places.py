#!/usr/bin/env python3
"""Bespoke mathematical coordinate projections, concrete intuition, role-specific
verification questions across all 139 indexed roles, and exact null-place classifiers
for all 33 checked equation scenes (1 + 1 + 4 + 16 + 11 = 33) and 21 typed Greek
operations (4 + 2 + 8 + 7 = 21).
"""
from __future__ import annotations

from typing import Any, Dict, List, Optional, Tuple


# =============================================================================
# PART I. FIVE-WAY NULL-PLACE PARTITION OF ALL 33 SCENES & FOUR-WAY GREEK OPS
# =============================================================================

SCENE_NULL_ARCHETYPES_META: Dict[str, Dict[str, str]] = {
    "I_NULL_BOUNDARY_EXCLUSION": {
        "code": "Archetype I (`E = 0, |N(R)| = 0`)",
        "title": "Null Boundary Exclusion & Null Forbidden Pairs",
        "nucleation_law": (
            "Closed-loop boundary circulation vanishes identically across all states (`E = 0`, `|H(p)| = |K| = 4`), "
            "emptying both excluded contingency shells (`|F_{0}| = |F_{0,1}| = 0`) and leaving interior "
            "Poynting cross-flux `E x B` and field energy density in Observation 2."
        ),
    },
    "II_NULL_FORBIDDEN_PAIRS_FREE_PRODUCT": {
        "code": "Archetype II (`|N(R)| = 0, |H(Omega)| = 1`)",
        "title": "Null Forbidden Joint Pairs (Free Cartesian Product)",
        "nucleation_law": (
            "Zero joint output pairs are forbidden (`N(R) = empty <=> A(R) = I_1 x I_2 = 2 x 2 = 4`), so all four "
            "agreement/disagreement contingency cells have unit weight `(1, 1, 1, 1)` and independent marginal "
            "channels intersect uniquely without cross-channel coupling defects."
        ),
    },
    "III_UNIFORM_FIBER_BUNDLE": {
        "code": "Archetype III (`U_min > 0, |H(Omega)| = 1`)",
        "title": "Uniform Positive-Alias Fiber Bundle (No Singular Rank Seam)",
        "nucleation_law": (
            "Single-observation unresolved aliasing is strictly positive at every state (`U_min >= 1`), while joint "
            "observation resolves every point to a singleton (`|H(Omega)| = 1`), forming a regular fiber bundle "
            "without singular rank-jump strata (e.g., gauge shifts cancelling uniformly or midpoint calibration telescoping)."
        ),
    },
    "IV_MIXED_RANK_DROP_STRATUM": {
        "code": "Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`)",
        "title": "Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)",
        "nucleation_law": (
            "Regular loci already have null aliasing (`U = 0`: digits and `VAR-*` variants without uppercase twins, "
            "or `dv != 0` dynamic trajectories), whereas singular/symmetric loci jump to `U > 0` (`t = 0` flat lift, "
            "`dv = 0` turnaround valley, `s = 0` Kraus damping, or `A/a` case pairs) until Observation 2 pins the branch."
        ),
    },
    "V_INTRINSIC_GAUGE_NULLSPACE": {
        "code": "Archetype V (`max |H(Omega)| > 1`)",
        "title": "Intrinsic Gauge / Symmetry Nullspace Surviving Joint Observation",
        "nucleation_law": (
            "Even after adjoining all declared observations (`U(x; Omega) = 0`), a non-singleton symmetry or singular "
            "fiber `|H(Omega)| > 1` survives (transformer zero-power origin `(0,0,s)`, `O(2)` wave phase in `maxwell_flux_bound`, "
            "sign reflection `q <-> -q`, or `m = 0` pencil degeneracy), forming an internal gauge group that only an "
            "external datum pin can break."
        ),
    },
}

GREEK_OP_NULL_REGIMES_META: Dict[str, Dict[str, str]] = {
    "G1_INJECTIVE_NULL_ALIAS_EMBEDDING": {
        "code": "Regime G1 (`U = 0` everywhere, `|H(Omega)| = 1`)",
        "title": "Injective Null-Alias Graph Embedding (`zeta`, `sigma`, `psi`, `Pi_prod`)",
        "nucleation_law": (
            "Observation 1 is already injective on `K` (`|H(p)| = 1, U = 0` at every state), so Observation 2 "
            "extracts a coarser structural invariant (divisor-totient decomposition, Hamming weight, LSB parity, "
            "or prime-subset sum) rather than resolving primary collisions."
        ),
    },
    "G2_EXACT_DIRECT_PRODUCT_DECOMPOSITION": {
        "code": "Regime G2 (`|N(R)| = 0, U > 0, |H(Omega)| = 1`)",
        "title": "Exact Orthogonal Direct-Product Split (`epsilon`, `kappa` on `F_2^7`)",
        "nucleation_law": (
            "Zero joint pairs are forbidden (`|N(R)| = 0` on `8 x 16 = 128` words): `[7,4,3]` syndrome leader "
            "`epsilon(w)` (`|H| = 16`) and codeword center `kappa(w)` (`|H| = 8`) factor `F_2^7` into an exact "
            "Cartesian product `w = epsilon(w) ^ kappa(w)`."
        ),
    },
    "G3_SINGLETON_JOINT_QUOTIENT": {
        "code": "Regime G3 (`|N(R)| > 0, U_max > 0, |H(Omega)| = 1`)",
        "title": "Singleton-Joint Fiber Quotient (`Phi`, `mu`, `tau`, `omega`, `chi`, `Delta`, `Sigma_sum`, `Theta_total`)",
        "nucleation_law": (
            "Observation 1 collapses arithmetic or coboundary equivalence classes (`U > 0`, e.g. `2 + 5 = 7` in "
            "`Sigma_sum`, constant shifts `(1,1,1)` in `Delta`, equal totients in `mu`), and Observation 2 "
            "eliminates all aliases down to `|H(Omega)| = 1` across a constrained joint locus (`|N(R)| > 0`)."
        ),
    },
    "G4_NON_SINGLETON_GAUGE_FIBER": {
        "code": "Regime G4 (`max |H(Omega)| > 1`)",
        "title": "Non-Singleton Symmetry / Torsion Fiber (`phi`, `lambda`, `nu_p`, `rho`, `Iota_incidence`, `Gamma_overlap`, `Eta_unit`)",
        "nucleation_law": (
            "Joint `(Obs 1, Obs 2)` invariants intentionally quotient out a finite symmetry or non-divisibility fiber "
            "(`S_4` bit-position permutations in `Iota_incidence` / `Gamma_overlap`, `k nmid L` zero-gated pairs in `phi`, "
            "`nu_p(n) = 0` prime independence in `nu_p`, or `r = 0` zero-absorber in `rho`)."
        ),
    },
}


def classify_scene_null_archetype(sm: Dict[str, Any]) -> Dict[str, str]:
    """Classify any of the 33 checked equation scenes into its exact Null-Place Archetype."""
    hj_max = sm["joint_horizon_min_max"][1]
    u_min, _ = sm["unresolved_U_primary_min_max"]
    e_s = sm["sample_not_H_primary"]
    nm = sm.get("shared_not_maybes_count", 0)
    if e_s == 0:
        key = "I_NULL_BOUNDARY_EXCLUSION"
    elif nm == 0 and hj_max == 1:
        key = "II_NULL_FORBIDDEN_PAIRS_FREE_PRODUCT"
    elif hj_max > 1:
        key = "V_INTRINSIC_GAUGE_NULLSPACE"
    elif u_min > 0:
        key = "III_UNIFORM_FIBER_BUNDLE"
    else:
        key = "IV_MIXED_RANK_DROP_STRATUM"
    out = dict(SCENE_NULL_ARCHETYPES_META[key])
    out["archetype_id"] = key
    return out


def classify_greek_op_null_regime(gm: Dict[str, Any]) -> Dict[str, str]:
    """Classify any of the 21 typed Greek operations into its exact Null-Place Regime."""
    hj_max = gm["joint_horizon_min_max"][1]
    _, u_max = gm["unresolved_U_primary_min_max"]
    nm = gm.get("shared_not_maybes_count", 0)
    if u_max == 0 and hj_max == 1:
        key = "G1_INJECTIVE_NULL_ALIAS_EMBEDDING"
    elif nm == 0 and hj_max == 1:
        key = "G2_EXACT_DIRECT_PRODUCT_DECOMPOSITION"
    elif hj_max == 1:
        key = "G3_SINGLETON_JOINT_QUOTIENT"
    else:
        key = "G4_NON_SINGLETON_GAUGE_FIBER"
    out = dict(GREEK_OP_NULL_REGIMES_META[key])
    out["regime_id"] = key
    return out


SCENE_BESPOKE_NULL_MECHANISM: Dict[str, str] = {
    "interaction_constitution:action_coefficient_return": "For `m != 0`, linear solve `(u - k*q)/m` isolates a unique branch, whereas at the singular locus `m = 0` (`|H(Omega)| in [1, 3]`) division drops rank into either `'empty'` (`u != k*q`) or an unpinned 1D gauge line `'all-real'` (`u == k*q`).",
    "interaction_constitution:admission_joint_parameters": "Zero joint output pairs are forbidden (`|N(R)| = 0`, `A(R) = I_1 x I_2 = 2 x 2 = 4`), so all four contingency cells carry unit weight `(1, 1, 1, 1)` and independent marginal channels `(a, b)` intersect uniquely without cross-channel coupling defects.",
    "interaction_constitution:alphabet_encoding_return": "Caseless numerals (`0..9`), punctuation, and technical variants (`VAR-*`) already sit at null primary aliasing (`U = 0`, singleton fiber), whereas ordinary Latin and Greek letters form 2-state uppercase/lowercase fibers (`U = 1`, bit-5 `0x20` shift) until Observation 2 restores exact codepoints.",
    "interaction_constitution:ancilla_counterexample": "Product states already have null primary aliasing (`U = 0`), whereas Bell/ancilla-entangled states share identical single-party reduced density matrices (`U = 1`) until joint two-subsystem correlation is read.",
    "interaction_constitution:atomic_dependencies": "Dimensionless atomic ratios collapse multi-constant scaling fibers (`U in [5, 10]`), and even after adjoining Observation 2 a 2-state sign/orientation symmetry (`|H(Omega)| in [1, 2]`) survives until a unit-convention datum is fixed.",
    "interaction_constitution:cosmological_units": "Non-degenerate Hubble/Planck unit combinations isolate singletons, while scale-cancelling combinations jump to `U <= 4` aliases resolved cleanly (`|H(Omega)| = 1`) once individual dimensional exponents are adjoined.",
    "interaction_constitution:dependent_constants": "Wave-speed product `mu0 * eps0 = 1/c^2` cancels the coupling factor `2*alpha*h/e^2` uniformly across every state (`U = 7` everywhere, regular 8-element fiber bundle), closing to singletons (`|H(Omega)| = 1`) when `(alpha, mu0, eps0)` are read.",
    "interaction_constitution:empty_source_not_zero": "Boolean solvability (`True` vs `False`) pools inhabited `x^2 = 0` with `x^2 = 1` (`U = 1`) and pools empty `()`, `undefined`, and `outside-domain` (`U = 2`), which Observation 2 separates into 5 distinct typed outcomes (`|H(Omega)| = 1`).",
    "interaction_constitution:energy_coercive_bound": "Positive-definite modes pin unique states, while zero-stiffness / neutral modes jump to `U <= 7` aliases and retain a surviving `|H(Omega)| in [1, 3]` nullspace along zero-energy directions.",
    "interaction_constitution:finite_return": "Injective return steps already sit at `U = 0`, whereas modular wrap-around collisions (`U = 1` across `|N(R)| = 4` forbidden pairs) require the retained quotient step in Observation 2 to separate.",
    "interaction_constitution:holonomy_not_emission": "Closed-loop boundary circulation vanishes identically across all 4 states (`E = 0`, `|H(p)| = |K| = 4`, `|N(R)| = 0`), emptying both excluded shells while interior Poynting flux `E x B` and energy density separate the states in Observation 2.",
    "interaction_constitution:join_projection_order": "Non-colliding join keys sit at `U = 0`, whereas shared projection keys (`U = 1` inside a `3 x 3` grid with `|N(R)| = 4` forbidden pairs) separate `project(R join S)` (`5` valid rows) from `(project R) join (project S)` (`9` pairs).",
    "interaction_constitution:linear_elimination": "Boundary sums (`z1 + z2 = +-4`) already isolate corners (`U = 0`), whereas balanced interior sums like `z1 + z2 = 0` pool up to 5 counter-flowing pairs (`U = 4`, `(-z, +z)`) until a second independent coordinate closes `|H(Omega)| = 1`.",
    "interaction_constitution:maxwell_flux_bound": "Scalar energy density and Joule heating `(E.J, E^2 + B^2)` leave transverse Poynting direction `E x B` unresolved (`U <= 20`), and even joint electromagnetic invariants preserve a continuous/discrete polarization rotation gauge (`|H(Omega)| in [1, 16]`).",
    "interaction_constitution:passive_storage_balance": "Extreme storage states have `U = 0`, while zero-net-sum balanced states (`y0 + y1 + y2 = 0`) pool up to 8 internal distributions (`U = 7`) until individual port balances resolve `|H(Omega)| = 1`.",
    "interaction_constitution:port_dual_transport": "Bilinear port power `e * f` hides reciprocal transformer scaling `(e/s)*(s*f)` (`U in [5, 26]`), and at the zero-effort/zero-flow origin `(0, 0, s)` a 3-state turns-ratio gauge (`|H(Omega)| = 3`) survives joint observation.",
    "interaction_constitution:power_preserving_interconnection": "Skew-symmetric gyrator/interconnection couplings conserve net port sum `e.f = 0` across `U <= 15` internal circulation states, retaining a 2-state orientation symmetry (`|H(Omega)| in [1, 2]`) on degenerate zero-transfer loci.",
    "interaction_constitution:quantum_channel_admission": "Full-rank Kraus damping channels separate cleanly, whereas singular damping boundary `s = 0` collapses Bloch inputs (`U <= 8`) and retains a 3-state phase/ancilla gauge fiber (`|H(Omega)| in [1, 3]`).",
    "interaction_constitution:quantum_context_return": "Across the 7-point Bloch cross, Pauli-Z and Pauli-X axes cover the origin so `E_12(x) = 0` at the center (`xor_gap = 1`), while off-axis states jump up to `U = 4` until complementary Pauli readings intersect at `|H(Omega)| = 1`.",
    "interaction_constitution:quantum_gram_bound": "Gram inner-product magnitudes erase global unitary/phase orientation (`U <= 7`), leaving a surviving unitary gauge fiber (`|H(Omega)| in [1, 4]`) even after all pairwise overlaps are measured.",
    "interaction_constitution:regular_lift_counterexample": "Away from the origin (`t != 0`) the trajectory is injective (`U = 0`), whereas at the flat seam `t = 0` (`exp(-1/t^2)` vs `0`) value and all Taylor derivatives agree (`U = 1`) until global branch identity is adjoined.",
    "interaction_constitution:rlc_mechanical_return": "Impedance/resonance ratios merge scaled `(R, L, C)` / `(b, m, k)` quadruples (`U in [4, 15]`), and uniform electromechanical scaling leaves an intrinsic `|H(Omega)| in [1, 4]` similarity fiber until an absolute unit pin is supplied.",
    "interaction_constitution:thermochemical_sign": "Equilibrium loci `fwd = bwd` collapse net reaction rate to zero across `14` temperature/concentration scales (`|H(Omega)| in [1, 14]`), whereas off-equilibrium states satisfy strict dissipation `(fwd - bwd)*ln(fwd/bwd) > 0`.",
    "magnetic:common_reference_return": "Single-terminal voltage differences leave floating reference offsets ambiguous (`U <= 18` across `|K| = 125`), closing to `|H(Omega)| = 1` once a common ground datum is adjoined.",
    "magnetic:cycle_flux_return": "Tree-branch potentials telescope around closed mesh cycles (`U <= 6`), requiring explicit cycle-flux holonomy readings in Observation 2 to pin `|H(Omega)| = 1` across `|K| = 27` states.",
    "magnetic:electromagnetic_gauge_transport": "Gradient gauge shifts `A -> A + d(chi)` cancel identically around every closed loop (`U = 2` uniform gauge fiber at every state), resolving to `|H(Omega)| = 1` once edge-gauge Fixing Observation 2 is read.",
    "magnetic:grounded_harmonic_offset": "AC harmonic amplitude readings erase DC offset and phase sign (`U <= 5` across `|K| = 108`), closing uniquely (`|H(Omega)| = 1`) when grounded DC reference and quadrature phase are retained.",
    "magnetic:magnetic_absolute_scale_return": "Normalized flux ratios sit at `U = 0` on asymmetric branches and jump to `U = 2` at scale-symmetric valleys (`dv = 0`), resolving to singletons (`|H(Omega)| = 1`) under absolute scale calibration.",
    "magnetic:mutual_energy_cross_terms": "Diagonal self-energies `L1*i1^2 + L2*i2^2` omit the mutual coupling sign `2*M*i1*i2` (`U <= 3` when `i1*i2 != 0`, `U = 0` on single-coil axes), which Observation 2 resolves to `|H(Omega)| = 1`.",
    "magnetic:nonlinear_energy_coenergy": "Linear magnetic regimes satisfy `W = W*` (`U = 0`), whereas saturating nonlinear curves split stored energy `W(lambda)` from coenergy `W*(i)` (`U = 1` until the Legendre dual pair `lambda*i = W + W*` is read).",
    "magnetic:nonlinear_feedforward_composes": "Zero-step transitions sit at `U = 0`, whereas equal-endpoint `'direct'` `(start, 2*step)` and `'split'` `((start, step), (start+step, step))` routes collide (`U = 1`) until intermediate waypoint history is retained.",
    "magnetic:section_independent_calibration": "Two-point calibration differences cancel uniform section shifts identically across every state (`U = 1` regular 2-sheet bundle across all `|K| = 32` profiles), closing to `|H(Omega)| = 1` once the basepoint section is recorded.",
    "magnetic:sensor_law_not_storage_law": "Terminal voltage/current snapshots conflate dissipative sensor response with conservative storage (`U in [1, 2]`), leaving a 2-state internal parameter gauge (`|H(Omega)| in [1, 2]`) on zero-excitation trajectories.",
}


def describe_role_null_nucleation(
    role_id: str,
    primary_scene_ref: str,
    primary_sc: Dict[str, Any],
) -> str:
    """Return a live, scene-specific analysis of active null places (`U_1=0`, `U_2=0`, `E=0`,
    `E_12=0`, `|N(R)|=0`, rank-drop seam, or `|H(Omega)|>1` gauge nullspace) and the 4-cell
    agreement/disagreement contingency partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)`."""
    arch = classify_scene_null_archetype(primary_sc)
    c_both_agree = primary_sc.get("prct_sig_empty", primary_sc["sample_H_joint"])
    c_obs1_only = primary_sc.get("prct_sig_further_only", primary_sc["sample_U_primary"])
    c_obs2_only = primary_sc.get("prct_sig_primary_only", max(0, primary_sc.get("sample_H_further", 1) - c_both_agree))
    c_neither = primary_sc.get("prct_sig_both", max(0, primary_sc["carrier_size"] - c_both_agree - c_obs1_only - c_obs2_only))
    xor_gap = primary_sc.get("prct_sig_xor_nonclosed_count", 0)
    u_min, u_max = primary_sc["unresolved_U_primary_min_max"]
    hj_min, hj_max = primary_sc["joint_horizon_min_max"]
    nm = primary_sc.get("shared_not_maybes_count", 0)

    null_badges: List[str] = []
    if c_obs1_only == 0:
        null_badges.append("`U_1(x) = 0` (null primary aliasing at anchor — Obs 1 already isolates this fiber)")
    if c_obs2_only == 0:
        null_badges.append("`U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor)")
    if primary_sc["sample_not_H_primary"] == 0:
        null_badges.append("`E(x) = 0` (total boundary annihilation — zero states excluded by Obs 1)")
    elif c_neither == 0:
        null_badges.append("`E_12(x) = 0` (total union cover `H(p) union H(f) = K` — every state matches at least one observation)")
    if nm == 0:
        null_badges.append("`|N(R)| = 0` (null forbidden joint pairs — free direct-product independence `A(R) = I_1 x I_2`)")
    if u_min == 0 and u_max > 0 and c_obs1_only > 0:
        null_badges.append(f"`U_min = 0 < U_max = {u_max}` (mixed regular/singular rank-drop seam across `K`)")
    if hj_max > 1:
        null_badges.append(f"`|H(Omega)| in [{hj_min}, {hj_max}]` (surviving internal gauge/symmetry nullspace)")

    null_summary = "; ".join(null_badges) if null_badges else "all four agreement/disagreement cells inhabited (`xor_gap = 0`)"
    scene_law = SCENE_BESPOKE_NULL_MECHANISM.get(primary_scene_ref, arch["nucleation_law"])
    xor_note = (
        f"Because a contingency cell vanishes, `xor_gap = {xor_gap}` pair(s) of inhabited disagreement signatures fail Boolean XOR closure."
        if xor_gap > 0
        else "Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`)."
    )
    return (
        f"**{arch['code']} — {arch['title']}**: At anchor `{primary_sc['sample_anchor']}`, the 4-cell agreement/disagreement "
        f"partition `(|F_empty|, |F_{{1}}|, |F_{{0}}|, |F_{{0,1}}|)` = `({c_both_agree}, {c_obs1_only}, {c_obs2_only}, {c_neither})` "
        f"(summing to `|K| = {primary_sc['carrier_size']}`) exhibits {null_summary}. {scene_law} {xor_note}"
    )


# =============================================================================
# PART II. COMPLETE 139-ROLE COORDINATE PROJECTIONS, CONCRETE INTUITION & Q3
# =============================================================================

ROLE_SPECIFICATIONS_139: Dict[str, Dict[str, str]] = {
    # --- 1. LATIN ALPHABET (26: LAT-A .. LAT-Z) ---
    "LAT-A": {
        "scene": "interaction_constitution:admission_joint_parameters",
        "state_tuple": "(k, a, b) in {(0,0,0), (1,0,1), (2,1,1), (3,1,0)}",
        "role_coordinate": "O(A; k, a, b) = a in {0, 1} (left channel admission projection)",
        "role_variation": "Delta(A; (k, a, b), (0, da, 0)) = da (annihilating companion channel db and instance shift dk)",
        "concrete_picture": "Picture two independent admission switches `(a, b)` on a 2x2 test bench (`|N(R)| = 0`): reading switch `a` alone splits the 4 states into `{0, 1}` and `{2, 3}`, leaving switch `b` completely free until channel 2 is read.",
    },
    "LAT-B": {
        "scene": "interaction_constitution:linear_elimination",
        "state_tuple": "(z1, z2) in {-2..2}^2",
        "role_coordinate": "O(B; z1, z2) = z1 + z2 (symmetric port-bridge sum)",
        "role_variation": "Delta(B; (z1, z2), (dz1, dz2)) = dz1 + dz2 (vanishing along counter-flow dz1 + dz2 = 0)",
        "concrete_picture": "Think of a two-pipe manifold whose external flowmeter reads only `z1 + z2`: equal-and-opposite internal recirculation `(z, -z)` produces `0` net external flow across 5 distinct internal states until individual branch telemetry is checked.",
    },
    # Evaluation Order & Minimal Interface across Latin, Greek, Operator & Concept coordinates:
    # - Every `role_coordinate` and `role_variation` string below is plain ASCII (zero backticks or
    #   LaTeX backslashes) so `build_bespoke_q3_for_role` embeds it cleanly inside inline code spans,
    #   while `concrete_picture` states both evaluation precedence (what must be subtracted, centered,
    #   or projected FIRST before NEXT) and the minimal completing coordinate pins.
    "LAT-C": {
        "scene": "interaction_constitution:rlc_mechanical_return",
        "state_tuple": "(C, L, r, v, i, u) in K_RLC (|K| = 144), cubic flux lambda = l*i + b*i^3, & two-plane lens A = I - U_1 - U_2 + b*U_2*U_1",
        "role_coordinate": "O(C; C, L, r, v, i, u) = ((C*v^2 + L*i^2)/2, v); Legendre W + W* = i*lambda (3/4 vs 1/4 quartic split)",
        "role_variation": "dv/dt = i / C annihilates i <-> -i and (r, u); two-plane lens curl A - A^T = b*(U_2*U_1 - U_1*U_2) != 0",
        "concrete_picture": "In `rlc_mechanical_return`, reading `(C*v^2 + L*i^2)/2` and `v` hides current sign `+-i` and drive `(r, u)` until rates are adjoined; for saturating cubic flux `lambda(i) = l*i + b*i^3`, Legendre transform `W + W* = i*lambda` splits quartic energy `3/4` vs coenergy `1/4`, while across two ordered gravitational-lens planes the antisymmetric Jacobian residual `A - A^T = b*(U_2*U_1 - U_1*U_2)` isolates inter-plane distance scaling `b`.",
    },
    "LAT-D": {
        "scene": "interaction_constitution:power_preserving_interconnection",
        "state_tuple": "(y1, y2, k) in {-2..2}^2 x {1, 2} (|K| = 50)",
        "role_coordinate": "O(D; y1, y2, k) = y1^2 + y2^2 (norm/drain invariant orthogonal to gyroscopic J_k y)",
        "role_variation": "y^T (J_k y) = y1*(-k*y2) + y2*(k*y1) = 0 (lossless skew-circulation nulling radial drain)",
        "concrete_picture": "Like an ideal gyroscope or lossless magnetic coupling `J_k y = (-k*y2, k*y1)`, perpendicular circulation spins the state around constant-norm circles `y1^2 + y2^2 = const` (`y . J_k y = 0`), hiding both rotation speed `k` and phase quadrant until velocity is read.",
    },
    "LAT-E": {
        "scene": "interaction_constitution:quantum_context_return",
        "state_tuple": "(x, y, z) on 7-point Bloch cross & Bose/Fermi [7,4,3] parity syndromes Pr_B(H*n === s) = Pr_F(H*eps === s)",
        "role_coordinate": "O(E; x, y, z) = ((1 + z)/2, (1 - z)/2); stabilizer parity check H*n mod 2 == H*eps mod 2",
        "role_variation": "Annihilates equatorial coherence z = 0; matched bias theta_i = (1-q_i)/(1+q_i) = 1-2*p_i equates Bose/Fermi syndromes",
        "concrete_picture": "Measuring a qubit in the `Z` basis gives `(0.5, 0.5)` across all five `z = 0` Bloch states until transverse `(x/2, -y/2)` is adjoined; on `[7,4,3]` stabilizer checks, matching edge parity bias `theta_i = (1 - q_i)/(1 + q_i) = 1 - 2*p_i` first makes thermal bosonic occupation `H*n mod 2` and Bernoulli fermionic Pauli `H*eps mod 2` syndrome distributions identical.",
    },
    "LAT-F": {
        "scene": "interaction_constitution:port_dual_transport",
        "state_tuple": "(e, f, s) in {-2..2}^2 x {1, 2, 3} (|K| = 75)",
        "role_coordinate": "O(F; e, f, s) = e * f (scale-invariant port power product, paired with flow s*f)",
        "role_variation": "Delta(e*f) = e*df + f*de + de*df (vanishing under ideal transformer scaling e -> e/s, f -> s*f)",
        "concrete_picture": "Across an ideal gearbox or transformer of ratio `s in {1, 2, 3}`, shaft power `P = e * f = (e/s)*(s*f)` stays invariant while flow `s*f` and effort `e/s` trade reciprocally — and at `(e, f) = (0, 0)`, all 3 ratios `s` form an intrinsic gauge fiber `|H(Omega)| = 3`.",
    },
    "LAT-G": {
        "scene": "interaction_constitution:passive_storage_balance",
        "state_tuple": "(q, p) in {-2..2}^2 (plus gauge loop A_ab and 16th slot 'G')",
        "role_coordinate": "O(G; q, p) = ((q^2 + p^2)/2, -p^2) (storage shell & ground conductance drain; slot 15 non-hex sentinel)",
        "role_variation": "dH/dt = -p^2 <= 0; coboundary shift p -> p - d, A -> A + partial(d) leaves loop phase invariant",
        "concrete_picture": "Ground `G` simultaneously anchors passive energy dissipation `dH/dt = -p^2`, gauge-invariant loop holonomy where shifting reference ground cancels around closed paths, and slot `15` of `123456789ABCDEFG` where `'G'` marks out-of-radix overflow rather than numeric `0`.",
    },
    "LAT-H": {
        "scene": "interaction_constitution:regular_lift_counterexample",
        "state_tuple": "t in {-4..4} under exp(-1/t^2), parity calibration bits(u)_k ^ r_k ^ delta_k = 0, & S_7 30-kernel PG(3,2) / Schreier zipper kappa_H",
        "role_coordinate": "O(H; t) = 0 if t == 0 else ('exp', -1/t^2); H(bits(u)) ^ H(r) ^ H(delta) = 0 & kappa_H(s, t) = e_s ^ e_t ^ e_(s ^ t)",
        "role_variation": "f(t) = f(-t) with d^n f/dt^n(0) = 0; 5040/168 = 30 F_2 kernels (15 + 15 PG(3,2)) vs 840 Q_sigma charts; 37,376 Schreier triples",
        "concrete_picture": "For Cauchy's flat curve `exp(-1/t^2)`, every derivative at `t = 0` vanishes while `t != 0` merges `+-t` until `sgn(t)` is read. Across `7! = 5,040` column permutations of `H_3`, binary parity yields `30` distinct `F_2` kernels (`172` intersections, splitting into two 15-system `A_7`-halves with `PG(3,2)` cross-incidence) vs `840` rational `Q_sigma` calibration projectors, while accumulating raw multi-hop syndromes **first** zips nonlinear coset leaders via the projective-line Schreier 2-cocycle `kappa_H(s, t) = e_s ^ e_t ^ e_(s ^ t)`.",
    },
    "LAT-I": {
        "scene": "interaction_constitution:admission_joint_parameters",
        "state_tuple": "(k, a, b) with k in {0, 1, 2, 3}, (a, b) in {0, 1}^2",
        "role_coordinate": "O(I; k, a, b) = k via H_a(k) intersect H_b(k) = {k} (instance identity recovery)",
        "role_variation": "Delta(I; k, dk) separates k in {0,1} (same a=0) via db != 0 and k in {1,2} (same b=1) via da != 0",
        "concrete_picture": "Neither switch `a` nor switch `b` alone identifies which of the 4 test-bench runs `k in {0,1,2,3}` occurred, yet intersecting `H_a` (`{0,1}` or `{2,3}`) with `H_b` (`{0,3}` or `{1,2}`) isolates every instance `k` uniquely (`|H(Omega)| = 1`).",
    },
    "LAT-J": {
        "scene": "interaction_constitution:join_projection_order",
        "state_tuple": "(k, a, b) in {(0,0,0), (1,0,1), (2,1,1), (3,2,0), (4,2,2)} (|K| = 5)",
        "role_coordinate": "O(J; k, a, b) = (a, b) vs marginal projections q_a(x) = a, q_b(x) = b",
        "role_variation": "B(R o p, E): projecting before joining creates 9 - 5 = 4 phantom Cartesian pairs absent from K",
        "concrete_picture": "In a 5-row relational table `(k, a, b)`, taking separate `SELECT DISTINCT a` (`3` values) and `SELECT DISTINCT b` (`3` values) and crossing them fabricates `|N(R)| = 4` phantom pairs like `(0, 2)` and `(1, 0)` that never existed on any actual row `k`.",
    },
    "LAT-K": {
        "scene": "interaction_constitution:linear_elimination",
        "state_tuple": "(z1, z2) in {-2..2}^2 (|K| = 25)",
        "role_coordinate": "O(K; z1, z2) = z1 - z2 (internal antisymmetric coupling fiber ker(z1 + z2))",
        "role_variation": "Delta(K; (z1, z2), (d, -d)) = 2*d along the 5-state zero-sum kernel z1 + z2 = 0",
        "concrete_picture": "When external bridge output `z1 + z2 = 0` looks completely idle, five internal counter-coupled states `(-2,2), (-1,1), (0,0), (1,-1), (2,-2)` remain live along `ker(z1 + z2)`; coupling coordinate `K` (`z1 - z2`) pins that hidden internal degree of freedom.",
    },
    "LAT-L": {
        "scene": "interaction_constitution:quantum_context_return",
        "state_tuple": "(x, y, z) in K_Bloch (|K| = 7) & coupled constant l = ln(2)",
        "role_coordinate": "O(L; x, y, z) = (x/2, -y/2) (transverse line coherence paired with longitudinal z)",
        "role_variation": "Delta(L; (x, y, 0), (dx, dy, 0)) = (dx/2, -dy/2) resolving the 5-state z = 0 equatorial fiber",
        "concrete_picture": "Along the equator `z = 0` of the 7-point Bloch cross, longitudinal measurement sees one 5-fold blur `{0, +X, -X, +Y, -Y}`; transverse coherence `L` (`(x/2, -y/2)`) separates all four phase directions from the maximally mixed center `(0, 0)`.",
    },
    "LAT-M": {
        "scene": "interaction_constitution:rlc_mechanical_return",
        "state_tuple": "(C, L, r, v, i, u) in K_RLC (|K| = 144) & span M(x) = U + E",
        "role_coordinate": "O(M; C, L, r, v, i, u) = (L, L*i^2/2, (u - v - r*i)/L) (inductive inertia & ambiguity span M)",
        "role_variation": "L * (di/dt) = u - v - r*i; M(x) = |K| - |H(Omega; x)| normalizes U/M + E/M = 1",
        "concrete_picture": "Subtracting electrostatic energy `0.5*C*v^2` from total RLC energy isolates kinetic/inductive storage `0.5*L*i^2`, while rate `di/dt = (u - v - r*i)/L` breaks the `i <-> -i` sign ambiguity (`|H(Omega)|` drops from `16` to `1` whenever `i != 0`).",
    },
    "LAT-N": {
        "scene": "interaction_constitution:empty_source_not_zero",
        "state_tuple": "(kind, x) in {('real-square',-1), ('real-square',0), ('real-square',1), ('reciprocal',0), ('positive-domain',0)}",
        "role_coordinate": "O(N; kind, x) = (admissible_bool, exact_fiber_or_domain_tag)",
        "role_variation": "Separates ('solutions', ()), ('undefined', 'nonzero-domain'), ('outside-domain', 'positive-real'), and ('solutions', (0,))",
        "concrete_picture": "Ask five basic equations for a real answer: `x^2 = -1` (no real roots `()`), `1/0` (`undefined`), `log(0)` on `x > 0` (`outside-domain`), `x^2 = 0` (valid root `0`), and `x^2 = 1` (`(-1, 1)`). A crude boolean `False` collapses the first three into one error bucket and risks confusing them with `0`.",
    },
    "LAT-O": {
        "scene": "interaction_constitution:join_projection_order",
        "state_tuple": "(k, a, b) in K_join (|K| = 5) & cyclic orbit difference O",
        "role_coordinate": "O(O; k, a, b) = a (outer port emission before internal join synchronization)",
        "role_variation": "q_a merges {0,1} (a=0) and {3,4} (a=2) with U in [0, 1]; 'O' ^ '0' == 0x7F anchors zero-sum orbit shifts",
        "concrete_picture": "Watching only outer port `a` of a two-stage pipeline tells you `a = 1` came uniquely from state `(2, 1, 1)` (`U = 0`), whereas `a = 0` or `a = 2` leaves `U = 1` hidden partner state until port `b` confirms synchronization.",
    },
    "LAT-P": {
        "scene": "interaction_constitution:port_dual_transport",
        "state_tuple": "(e, f, s) in {-2..2}^2 x {1, 2, 3}, projector P^2 = P, & balanced homodyne port sum S_meas = I_+ + I_-",
        "role_coordinate": "O(P; e, f, s) = (e * f, e / s); excursion P*B*A*P - (P*B*P)*(P*A*P) = P*B*Q*A*P; D_theta = (D_meas - eps*S_meas)/(1 - eps^2)",
        "role_variation": "Resolves reciprocal port scale e * f = (e/s)*(s*f) for e*f != 0 and self-calibrates photodiode gain drift eps = (S_0 - S_90)/(D_0 - D_90)",
        "concrete_picture": "Reading scalar power `e * f = 2` leaves `U > 0` candidate `(effort, flow)` pairs across ratios `s` until potential `e/s` pins the operating point; for sequential projections, `P*B*A*P - (P*B*P)*(P*A*P) = P*B*Q*A*P` isolates the orthogonal excursion through `Q = I - P`, while retaining a balanced homodyne detector's discarded port sum `S_meas = I_+ + I_-` cancels unknown photodiode gain drift `eps` in situ with `0` error.",
    },
    "LAT-Q": {
        "scene": "interaction_constitution:passive_storage_balance",
        "state_tuple": "(q, p) in {-2..2}^2 (|K| = 25) & Euclidean floor q = floor(b*x/m)",
        "role_coordinate": "O(Q; q, p) = (q^2 + p^2)/2; arithmetic q(m, b; x) = (b*x - r)/m",
        "role_variation": "Breaks 8-fold O(2) energy-shell symmetry {(+-1, +-2), (+-2, +-1)} via velocity/quench ((p, -q-p), -p^2, p)",
        "concrete_picture": "On the phase grid `{-2..2}^2`, energy `0.5*(q^2 + p^2) = 5/2` groups 8 lattice points `(+-1, +-2), (+-2, +-1)` into one circular shell (`U = 7`); reading damped velocity `(p, -q - p)` pins the exact `(q, p)` state (`U -> 0`), just as `floor(b*x/m)` counts completed `m`-wraps.",
    },
    "LAT-R": {
        "scene": "interaction_constitution:finite_return",
        "state_tuple": "(k, a, b) in {(0,0,0),(1,0,1),(2,1,1),(3,1,2),(4,2,0)} & calibration (s0, s1, s2)",
        "role_coordinate": "O(R; k, a, b) = b (phase-shifted return coordinate); r(x; s) = x - s(q(x))",
        "role_variation": "Telescoping (s2 - s1) + (s1 - s0) = s2 - s0 cancels intermediate datum s1; H_a intersect H_b = {k}",
        "concrete_picture": "In a 5-step staggered return relay `(0,0)->(0,1)->(1,1)->(1,2)->(2,0)`, neither forward yield `a` nor return `b` alone pins step `k`, yet their intersection `H_a intersect H_b` locks every step uniquely — while across 3 sensor stations `s0, s1, s2`, `s2 - s0` cancels intermediate drift `s1`.",
    },
    "LAT-S": {
        "scene": "interaction_constitution:quantum_channel_admission",
        "state_tuple": "(s, r) in quantum_channel_admission (|K| = 21) & OU lag-slope S = R'(0^+) -> (Q = -(S+S^T), J = (S-S^T)/2)",
        "role_coordinate": "O(S; s, r) = (s*r_x, s*r_y, 1 - s^2 + s^2*r_z); drift reconstruction A = (J - Q/2)*C^(-1) from (C, S)",
        "role_variation": "At s = 0 all 7 Bloch inputs collapse onto (0, 0, 1) (|H(p)| = 8); S + S^T = -Q separates diffusion from circulation J = (S - S^T)/2",
        "concrete_picture": "At complete Kraus damping `s = 0`, all 7 qubit inputs collapse onto `(0, 0, 1)` unless pre-channel state `r` is logged; in continuous Ornstein–Uhlenbeck / Kalman tomography, evaluating zero-lag covariance slope `S = R'(0^+)` **first** splits thermal diffusion `Q = -(S + S^T)` from steady-state probability circulation `J = (S - S^T)/2` so `(C, S)` pins drift `A = (J - Q/2)*C^(-1)`.",
    },
    "LAT-T": {
        "scene": "interaction_constitution:regular_lift_counterexample",
        "state_tuple": "t in {-4..4} & signed transition matrix T_m (|det T_m| = 2^(m-1))",
        "role_coordinate": "O(T; t) = ('unique', sgn(t)) for t != 0 else ('all-real',) (directional time/branch orientation)",
        "role_variation": "Restores odd sign sgn(t) annihilated by t^2 in exp(-1/t^2) and intertwines L_D = T_m L_nu T_m^(-1)",
        "concrete_picture": "Because `exp(-1/t^2)` depends only on `t^2`, past `-t` and future `+t` produce identical smooth readings (`U = 1` for `t != 0`); transition coordinate `T` records the odd orientation `sgn(t)` while flagging the `t = 0` flat singularity where unique analytic continuation fails.",
    },
    "LAT-U": {
        "scene": "interaction_constitution:ancilla_counterexample",
        "state_tuple": "state in {'bell', 'classical', 'product'} (|K| = 3) & 4-qubit Pauli split 256 = 136 symmetric + 120 skew",
        "role_coordinate": "O(U; state) = Tr_B(rho_AB) vs partial transpose rho^(T_B); Pauli transpose parity (-1)^wt(x & z) on F_2^8",
        "role_variation": "Tr_B('bell') == Tr_B('classical') == I_2/2 (U = 1); symplectic inner product splits 256 Paulis into 136 bosonic + 120 fermionic",
        "concrete_picture": "Inspect qubit `A` alone (`Tr_B`): a Bell pair and a classical 50/50 mixture share `0.5 * I_2` (`U = 1`) until partial transposition `rho^(T_B)` exposes the `-1/2 < 0` eigenvalue; across 4 qubits (`4^4 = 256` unsigned Paulis), matrix transposition `P^T = (-1)^wt(x & z) P` splits the operator algebra into `136` symmetric two-boson operators and `120` skew-symmetric two-fermion operators.",
    },
    "LAT-V": {
        "scene": "interaction_constitution:port_dual_transport",
        "state_tuple": "(e, f, s) in port_dual_transport, (C, L, r, dv) in magnetic_absolute_scale_return, & Tolman-Klein (T(x), mu(x))",
        "role_coordinate": "O(V) = (e*f, e/s) & C*dv; Tolman-Klein N(x) = T_0/T(x) and q*Phi(x) = E_0 - mu(x)*T_0/T(x)",
        "role_variation": "At dv = 0, C*dv = 0 leaves |H(p)| = 3 (27 of 81 valley states); T(x)*N(x) = T_0 pins lapse N(x) before Phi(x)",
        "concrete_picture": "At the turnaround valley `dv = 0` (`27` of `81` states in `magnetic_absolute_scale_return`), `i = C*0 = 0` silences dynamic current until static calibration pins `C`; in relativistic electro-gravito-thermal equilibrium, inverting Tolman redshifted temperature `N(x) = T_0 / T(x)` **first** unblinds Klein electrochemical invariance `mu(x)*N(x) + q*Phi(x) = E_0` to recover electrostatic potential `Phi(x)` algebraically with zero PDE integration.",
    },
    "LAT-W": {
        "scene": "interaction_constitution:thermochemical_sign",
        "state_tuple": "('thermal', T_h, T_c, k) U ('chemical', fwd, bwd) (|K| = 244)",
        "role_coordinate": "O(W) = k*(T_h - T_c)^2 / (T_h*T_c) or (fwd - bwd)*(ln fwd - ln bwd) >= 0 (entropy dissipation)",
        "role_variation": "Symmetric under (T_h, T_c) <-> (T_c, T_h) and zero on equilibrium T_h = T_c or k = 0 (|H(Omega)| <= 14)",
        "concrete_picture": "Entropy production `(T_h - T_c)^2 / (T_h*T_c) >= 0` measures irreversible work loss yet is blind to which reservoir is hot (`T_h <-> T_c`), and at zero conductivity `k = 0` or equal rates `fwd = bwd` collapses whole equilibrium families into a shared zero-dissipation nullspace.",
    },
    "LAT-X": {
        "scene": "interaction_constitution:maxwell_flux_bound",
        "state_tuple": "(E, B) in ({-1,0,1}^2)^2 (|K| = 81) & null Maxwell bivector projector X_f^2 = u*X_f",
        "role_coordinate": "O(X; E, B) = (|E|^2 + |B|^2, E_1*B_2 - E_2*B_1); null wave condition |E|^2 - |B|^2 = 0, E . B = 0 => X_f^2 = u*X_f",
        "role_variation": "(|E|^2 + |B|^2)^2 - 4*(E x B)^2 = (|E|^2 - |B|^2)^2 + 4*(E . B)^2 >= 0; O(2) polarization gauge |H(Omega)| in [1, 16]",
        "concrete_picture": "Scalar energy `|E|^2 + |B|^2 = 2` pools 32 planar `(E, B)` states (`U = 20`) until Poynting cross-flux `E x B` separates standing fields from traveling waves (saturating `(|E|^2 + |B|^2)^2 = 4*|E x B|^2` precisely on rank-1 null waves `|E| = |B|, E . B = 0` where `X_f^2 = u*X_f`), leaving `O(2)` polarization gauge `|H(Omega)| in [1, 16]`.",
    },
    "LAT-Y": {
        "scene": "interaction_constitution:finite_return",
        "state_tuple": "(k, a, b) in {(0,0,0), (1,0,1), (2,1,1), (3,1,2), (4,2,0)} (|K| = 5)",
        "role_coordinate": "O(Y; k, a, b) = a (yielded primary output channel paired with staggered return b)",
        "role_variation": "q_a merges {0,1} and {2,3} (U = 1 at k in {0..3}, U = 0 at k = 4); Y = J - X satisfies det(Y) = -3",
        "concrete_picture": "In the 5-state staggered relay `(k, a, b)`, output `Y = a` uniquely pins terminal state `(4, 2, 0)` (`a = 2, U = 0`), while `a in {0, 1}` each match 2 consecutive steps (`U = 1`) that require staggered return `b` to separate.",
    },
    "LAT-Z": {
        "scene": "interaction_constitution:holonomy_not_emission",
        "state_tuple": "(E, B) over closed triangle edges ((2,0), (-1,1), (-1,-1)) (|K| = 4)",
        "role_coordinate": "O(Z; E, B) = (sum E . dl, sum B . dl) = (0, 0) (closed-loop zero circulation)",
        "role_variation": "Total boundary annihilator E = 0, |H(p)| = 4, U = 3; interior (E x B, (|E|^2+|B|^2)/2) separates all 4 states",
        "concrete_picture": "Integrate any uniform `(E, B)` field around a closed triangle: because the edge vectors sum to `(0, 0)`, loop circulation is identically `(0, 0)` on all 4 states (`E = 0` excluded). Zero boundary circulation never implies zero interior Poynting radiation `E x B`.",
    },

    # --- 2. GREEK ALPHABET (24: GR-alpha .. GR-omega) & 6 VARIANTS ---
    "GR-alpha": {
        "scene": "interaction_constitution:dependent_constants",
        "state_tuple": "(alpha, h, e, c) in {1/137, 1/136} x {1, 2}^3 (|K| = 16)",
        "role_coordinate": "O(alpha) = (1/c^2, (alpha, mu0, eps0)) where mu0 = 2*alpha*h/(e^2*c), eps0 = e^2/(2*alpha*h*c)",
        "role_variation": "mu0 * eps0 = 1/c^2 cancels 2*alpha*h/e^2 identically (|H(p)| = 8, U = 7 -> |H(Omega)| = 1)",
        "concrete_picture": "Multiply vacuum permeability `mu0 = 2*alpha*h/(e^2*c)` by permittivity `eps0 = e^2/(2*alpha*h*c)`: the coupling factor `2*alpha*h/e^2` cancels out completely (`mu0*eps0 = 1/c^2`), hiding 8 combinations of `(alpha, h, e)` behind the same light speed `c` until `(alpha, mu0, eps0)` are read separately.",
    },
    "GR-beta": {
        "scene": "interaction_constitution:thermochemical_sign",
        "state_tuple": "('thermal', T_h, T_c, k) with beta_h = 1/T_h, beta_c = 1/T_c (|K| = 244)",
        "role_coordinate": "O(beta) = (k*(T_h - T_c)*(1/T_c - 1/T_h), sgn(T_h - T_c))",
        "role_variation": "Entropy production q*(beta_c - beta_h) >= 0 is even under T_h <-> T_c; sgn(T_h - T_c) restores heat-flow arrow",
        "concrete_picture": "Heat flowing between reservoirs `T_h` and `T_c` produces entropy proportional to `(T_h - T_c)*(beta_c - beta_h) >= 0`: that scalar rate cannot tell whether reservoir 1 is hotter than reservoir 2 or vice versa until the directional sign `sgn(T_h - T_c)` is recorded.",
    },
    "GR-gamma": {
        "scene": "interaction_constitution:energy_coercive_bound",
        "state_tuple": "(q, gamma, E_extra, W) in K_coercive (|K| = 36), Gamma_overlap(x, y) = 2*wt(x & y), & PPN Shapiro (1 + gamma)",
        "role_coordinate": "O(gamma) = q^2 + 2*(E_extra + W)/gamma; op Gamma_overlap(x, y) = 2*wt(x & y); (d_omega - omega^-1)Phi = (p - 1)*omega^(p-1)",
        "role_variation": "Annihilates q <-> -q and dE_extra + dW = 0; rank-1 coherence Gamma_ij*Gamma_jk = Gamma_jj*Gamma_ik; p = 1 GR nulled",
        "concrete_picture": "Stiffness `gamma` bounds `q^2 <= q^2 + 2*(E_extra + W)/gamma` while trading `E_extra` against `W` until internal energy is measured; bitwise `Gamma_overlap` captures the carry `2*wt(x & y)` dropped by XOR, rank-1 coherence closes `Gamma_{ij}*Gamma_{jk} = Gamma_{jj}*Gamma_{ik}`, and `(d_omega - omega^-1)` annihilates `p = 1` gravitational phase to isolate magnetized cold-plasma dispersion before recovering PPN `1 + gamma`.",
    },
    "GR-delta": {
        "scene": "interaction_constitution:action_coefficient_return",
        "state_tuple": "(m, k, q, u) in action_coefficient_return (|K| = 54), lever Delta = floor(mu*x_0/W) - floor(C/W), & 3-body Romer dipole",
        "role_coordinate": "O(delta; m, k, q, u) = solver_branch(m*x + k*q = u); Delta = floor(mu*x_0/W) - floor(C/W) = floor(mu*x_L/M) - floor(C/M)",
        "role_variation": "m = 0 bifurcates into 'all-real' vs 'empty'; Delta + Delta_bar = mu; Romer dipole sum mu_j*Delta X_j = 0 broken by 1/r^3 tidal sieve",
        "concrete_picture": "In `m*x + k*q = u`, singular `m = 0` bifurcates into `'empty'` vs `'all-real'`; across binary/ternary levers, multiplying by `mu` **first** gives scale-symmetric descent `Delta = floor(mu*x_0/W) - floor(C/W) = floor(mu*x_L/M) - floor(C/M)` (`Delta + Delta_bar = mu`), while in 3-body ephemerides, barycentric-preserving shifts `sum mu_j * Delta X_j = 0` sit in the `1/c` Rømer light-time null fiber and require the `1/r^3` Newtonian tidal sieve (`Delta a_E != 0`) to resolve.",
    },
    "GR-epsilon": {
        "scene": "interaction_constitution:dependent_constants",
        "state_tuple": "w in F_2^7 (|K(op)| = 128) & (alpha, h, e, c) in dependent_constants (|K| = 16)",
        "role_coordinate": "O(epsilon; w) = 0 if H*w == 0 else 2^(syn(w)-1) ([7,4,3] minimum-weight coset leader)",
        "role_variation": "epsilon(w ^ c) = epsilon(w) for all 16 codewords c in ker(H); |N(R)| = 0 on 8 x 16 = 128",
        "concrete_picture": "Every 7-bit word `w in {0..127}` splits into a nearest `[7,4,3]` codeword `kappa(w)` (`16` choices) XORed with a single-bit error leader `epsilon(w)` (`8` choices: `0` or bit `0..6`), forming an exact `8 x 16 = 128` grid with zero forbidden pairs (`|N(R)| = 0`).",
    },
    "GR-zeta": {
        "scene": "interaction_constitution:rlc_mechanical_return",
        "state_tuple": "n in {1..16} in op zeta & (C, L, r, v, i, u) in rlc_mechanical_return (|K| = 144)",
        "role_coordinate": "O(zeta; n) = sum_{d | n} phi(d) = n (Gauss divisor-totient cumulation); RLC damping r*i^2",
        "role_variation": "Injective U = 0 on op zeta (Obs 2 unpacks tuple((d, phi(d)) for d | n)); RLC static energy nulls r until di/dt",
        "concrete_picture": "Group the `n` fractions `1/n, 2/n, ..., n/n` by their reduced denominators `d | n`: each divisor `d` contributes `phi(d)` reduced fractions so `sum_{d|n} phi(d) = n` (`U = 0` injective total, with Observation 2 unpacking the exact divisor-totient fibers).",
    },
    "GR-eta": {
        "scene": "interaction_constitution:passive_storage_balance",
        "state_tuple": "(w, x) for 1 <= w <= 5, 0 <= x < 2^w (|K(op)| = 62) & (q, p) in passive_storage_balance",
        "role_coordinate": "O(Eta_unit; w, x) = (-x) mod 2^w = (((2^w - 1) ^ x) + 1) mod 2^w (two's-complement negation)",
        "role_variation": "At x = 0, (-0) mod 2^w = 0 merges all 5 register widths w in {1..5} (U = 4) until wall (2^w - 1) ^ x is read",
        "concrete_picture": "In binary hardware, two's-complement negation `(-x) mod 2^w` flips all `w` bits (`(2^w - 1) ^ x`) and adds unit carry `+1`; for `x = 0`, that `+1` overflows every width `w in {1..5}` back to `0`, hiding the register width `w` until the ones'-complement mask `2^w - 1` is inspected.",
    },
    "GR-theta": {
        "scene": "interaction_constitution:quantum_context_return",
        "state_tuple": "(a, b, c) in {0..3}^3 in op Theta_total (|K| = 64) & Bloch (x, y, z) (|K| = 7)",
        "role_coordinate": "O(Theta_total; a, b, c) = a + b + c (constrained simplex total orthogonal to coboundary Delta)",
        "role_variation": "C_Theta = (1, 1, 1) annihilates zero-sum plane da + db + dc = 0 (up to |H| = 12 triples at sum 4 or 5)",
        "concrete_picture": "Knowing only the 3-counter total `a + b + c = 4` on `{0..3}^3` leaves `12` different weak compositions `(a, b, c)` unresolved (`U = 11`); pairing total `Theta_total` with cycle differences `Delta = (b-a, c-b, a-c)` reconstructs `(a, b, c)` uniquely.",
    },
    "GR-iota": {
        "scene": "interaction_constitution:port_dual_transport",
        "state_tuple": "(x, y) in {0..15}^2 in op Iota_incidence (|K| = 256) & split-exact kernel inclusion iota",
        "role_coordinate": "O(Iota_incidence; x, y) = wt(x & y) paired with wt(x | y); iota : ker(q; s) -> K",
        "role_variation": "wt(x ^ y) = wt(x | y) - wt(x & y); S_4 bit-permutation symmetry leaves |H(Omega)| > 1 gauge orbits",
        "concrete_picture": "Comparing two 4-bit masks `(x, y)` by intersection count `wt(x & y)` alone pools all `81` disjoint mask pairs `(x & y = 0)` together; adding union count `wt(x | y)` fixes Hamming distance `wt(x ^ y)` while leaving bit-slot permutation symmetry intact.",
    },
    "GR-kappa": {
        "scene": "interaction_constitution:thermochemical_sign",
        "state_tuple": "w in F_2^7 in op kappa (|K| = 128) & floor incidence kappa_m(u, h) = floor((u+h-1)/m)",
        "role_coordinate": "O(kappa; w) = w ^ epsilon(w) in ker(H) (nearest [7,4,3] Hamming codeword center)",
        "role_variation": "Annihilates all 7 single-bit errors e_1..e_7 around each codeword (|H(p)| = 8, U = 7, |N(R)| = 0)",
        "concrete_picture": "Each of the 16 `[7,4,3]` codewords sits at the center of a Hamming ball of `1 + 7 = 8` 7-bit words: projection `kappa(w)` maps all 8 words in the ball onto its codeword center (`U = 7`), paired on the same word `w` with coset leader `epsilon(w)` (`w = kappa(w) ^ epsilon(w)` in `GR-epsilon`).",
    },
    "GR-lambda": {
        "scene": "interaction_constitution:cosmological_units",
        "state_tuple": "m in {2..16} in op lambda, cubic flux lambda(i) = l*i + b*i^3 at zero energy reference, cosmological_units",
        "role_coordinate": "O(lambda; m) = lcm_{gcd(a,m)=1} ord_m(a); W(i) = l*i^2/2 + 3*b*i^4/4 vs W*(i) = l*i^2/2 + b*i^4/4",
        "role_variation": "lambda(m) < phi(m) at m in {8,12,15,16} in the table. At reference zero W + W* = i*lambda and W - W* = b*i^4/2",
        "concrete_picture": (
            "Modulo 8 every unit (1, 3, 5, 7) squares to 1. Thus the exponent is 2 and the order is 4. Further examples at 20, 21 and 24 are outside this table.\n"
            "- **Misunderstanding Addressed:** A flux measurement and a stored energy are different even when their reference choices agree. The same symbol $\\lambda$ also denotes the exponent of the unit group in the arithmetic example.\n"
            "- **Space Bridged:** For $\\lambda=ai+i^3$, coenergy $W^*$ integrates $\\lambda\\,di$ and stored energy $W$ integrates $i\\,d\\lambda$ at fixed $a,c_0$. Their sum is $i\\lambda$.\n"
            "- **Reason:** At $i=0$ the record $(\\lambda,W)=(0,c_0)$ contains the reference and leaves the coefficient $a$ free. The differential at that same point is $(a\\,di,dc_0)$ even if $a$ is varying. With $di=0$ the coefficient remains unexpressed. With a known nonzero current variation the flux variation distinguishes it.\n"
            "- **Failing Twin:** At $i=a=1,c_0=0$ flux is 2, coenergy is $3/4$, energy is $5/4$ and the current derivative of stored energy is 4. Differentiating the wrong quantity happens to agree at zero."
        ),
    },
    "GR-mu": {
        "scene": "interaction_constitution:thermochemical_sign",
        "state_tuple": "n in {1..16} in op mu & chemical potential mu in thermochemical_sign (|K| = 244)",
        "role_coordinate": "O(mu; n) = sum_{d | n} mu(n/d) * d = phi(n) paired with divisor-Mobius profile ((d, mu(n/d)))",
        "role_variation": "mu(k) = 0 annihilates all square-divisible quotients p^2 | k; resolves equal-totient fibers phi(3)=phi(4)=phi(6)=2",
        "concrete_picture": "Möbius inversion `sum_{d|n} mu(n/d)*d = phi(n)` sieves out non-coprime multiples by assigning `mu = 0` to every square-divisible factor `p^2 | k`; where `phi(n) = 2` merges `n in {3, 4, 6}` (`U = 2`), the divisor-Möbius tuple `((d, mu(n/d)))` recovers `n` uniquely.",
    },
    "GR-nu": {
        "scene": "interaction_constitution:atomic_dependencies",
        "state_tuple": "(n, p) in {1..24} x {2, 3, 5} in op nu_p (|K| = 72) & (m, M, c, R) in atomic_dependencies",
        "role_coordinate": "O(nu_p; n, p) = v_p(n) paired with p-free unit part n // p^v_p(n); Rydberg shift M/(m+M)*c*R",
        "role_variation": "v_p(n*q) = v_p(n) for p nmid q; at v_p(n) = 0, (0, n) leaves prime p in {2,3,5} unpinned when p nmid n",
        "concrete_picture": "Stripping powers of prime `p` splits `n = p^v_p(n) * u`: when `v_p(n) >= 1`, `(v_p(n), u)` determines `p = (n/u)^(1/v_p)` uniquely, whereas at the null valuation `v_p(n) = 0` (`p` does not divide `n`), `(0, 1)` matches all three primes `p in {2, 3, 5}` (`|H(Omega)| = 3`).",
    },
    "GR-xi": {
        "scene": "interaction_constitution:admission_joint_parameters",
        "state_tuple": "(k, a, b) in {(0,0,0), (1,0,1), (2,1,1), (3,1,0)} (|K| = 4)",
        "role_coordinate": "O(xi; k, a, b) = b (transverse fluctuation channel) & mismatch parity a ^ b",
        "role_variation": "Separates (0,0,0) from (1,0,1) and (2,1,1) from (3,1,0) with |N(R)| = 0 independent channels",
        "concrete_picture": "On the 4-state independent parameter square `(a, b) in {0, 1}^2` (`|N(R)| = 0`), while `LAT-A` reads primary channel `a`, `GR-xi` records transverse channel `b` and parity fluctuation `a ^ b`, pinning the exact diagonal vs. off-diagonal state.",
    },
    "GR-omicron": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "(glyph, codepoint) in glyph_multiplex_rows (|K| = 117; U+039F = 927, U+03BF = 959)",
        "role_coordinate": "O(omicron) = ('case-family', 'Greek', 'omicron') paired with ('discrete-codepoint', cp)",
        "role_variation": "959 ^ 927 = 32 (last Greek letter with XOR case jump 32 before pi jumps to 96); separates 'O', '0', 'Ο'",
        "concrete_picture": "On a page or screen, Greek Omicron `Ο` (`U+039F`), Latin `O` (`U+004F`), and digit `0` (`U+0030`) can look like identical ovals; `alphabet_encoding_return` separates their scripts immediately while leaving `Ο/ο` as a 2-state case pair (`U = 1`) resolved by codepoint.",
    },
    "GR-pi": {
        "scene": "interaction_constitution:cosmological_units",
        "state_tuple": "mask in {0..15} on (2,3,5,7) in op Pi_prod & (H, hbar, c, G, omega) in cosmological_units",
        "role_coordinate": "O(Pi_prod; mask) = prod_{j in mask} p_j (injective U = 0); vacuum ratio 3*omega*H^2*hbar^3*c^5/(8*G)",
        "role_variation": "P(x)*P(y) = P(x ^ y) * P(x & y)^2; resolves Sigma_sum collision 2 + 5 = 7 via 2 * 5 = 10 != 7",
        "concrete_picture": "By unique prime factorization on subsets of `(2, 3, 5, 7)`, product `Pi_prod` has zero collisions (`U = 0` everywhere) and breaks the subset-sum tie `{2, 5}` vs `{7}` (`2+5 = 7`, whereas `2*5 = 10 != 7`), while in `cosmological_units` fixing `(H, hbar, c, omega)` pins `G`.",
    },
    "GR-rho": {
        "scene": "interaction_constitution:quantum_gram_bound",
        "state_tuple": "(b, m, r) in op rho (|K| = 112), (u, v) in quantum_gram_bound (|K| = 36), & wrapped thermal photon remainder N = L*Q + R",
        "role_coordinate": "O(rho; b, m, r) = ((b*r) mod m, floor(b*r / m)); Gram (|u|^2, |v|^2, <u, v>); wrapped ratio P(R = 1)/P(R = 0) = q",
        "role_variation": "b*r = m*floor(b*r/m) + ((b*r) mod m); |<u,v>|^2 <= |u|^2*|v|^2 with U(1) gauge; 3-port loop residual Gamma_ij*Gamma_jk - Gamma_jj*Gamma_ik",
        "concrete_picture": "Knowing vector lengths `(|u|^2, |v|^2)` bounds `|<u, v>|^2 <= |u|^2*|v|^2` (`|N(R)| = 191`) while leaving relative phase free (`U <= 7`) and retaining a global `U(1)` gauge (`|H(Omega)| <= 4`), while wrapped modulo-`L` photon remainders recover exact cavity temperature `q = P(R = 1)/P(R = 0)` when `Q` saturates and 3-port coherence loops `Gamma_01*Gamma_12 - Gamma_11*Gamma_02 != 0` catch rank-2 thermal contamination invisible to 2-port Cauchy-Schwarz bounds.",
    },
    "GR-sigma": {
        "scene": "interaction_constitution:passive_storage_balance",
        "state_tuple": "x in {0..15} in ops sigma/Sigma_sum, 15*sigma_SB*e^4*m_e*c = 16*pi^5*k_B^4*eps_0^2*R_inf, & 6-axis covariance",
        "role_coordinate": "O(sigma; x) = (15 ^ x, wt(x)); Planck-eliminated loop 15*sigma_SB*e^4*m_e*c = 16*pi^5*k_B^4*eps_0^2*R_inf",
        "role_variation": "Sigma_sum merges {2,5} and {7} (resolved by Pi_prod); 6-axis tomography pins 12-DoF (Sigma_xx, Sigma_vv) leaving 9-DoF Sigma_xv null",
        "concrete_picture": "Subset sum `Sigma_sum` on `(2,3,5,7)` collides at `2 + 5 = 7` until `Pi_prod` resolves `10 != 7`; over the 7-axis SI lattice, eliminating `h` links Stefan–Boltzmann `sigma_SB` to Rydberg `R_inf` via `15*sigma_SB*e^4*m_e*c = 16*pi^5*k_B^4*eps_0^2*R_inf`, while 6-axis directional variance pins `12`-DoF `(Sigma_xx, Sigma_vv)` and leaves the `9`-DoF position-velocity cross-covariance `Sigma_xv` in the null fiber.",
    },
    "GR-tau": {
        "scene": "interaction_constitution:port_dual_transport",
        "state_tuple": "n in {1..24} in op tau (|K| = 24) & (e, f, s) in port_dual_transport (|K| = 75)",
        "role_coordinate": "O(tau; n) = #{d : d | n} paired with ordered divisor tuple divisors(n)",
        "role_variation": "sum_{m=1}^n tau(m) = sum_{k=1}^n floor(n/k); tau(n) = 2 merges all 9 primes in {1..24} (U = 8) until divisors(n)",
        "concrete_picture": "Counting divisors `tau(n)` pools all 9 primes in `{1..24}` into `tau = 2` (`U = 8`) and pools `{6, 8, 10, 14, 15, 21, 22}` into `tau = 4` (`U = 6`), even confusing prime cube `8` with semiprime `6` until the divisor tuple `divisors(n)` is retained.",
    },
    "GR-upsilon": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "(glyph, codepoint) in glyph_multiplex_rows (|K| = 117; U+03A5 = 933, U+03C5 = 965)",
        "role_coordinate": "O(upsilon) = ('case-family', 'Greek', 'upsilon') paired with ('discrete-codepoint', cp)",
        "role_variation": "965 ^ 933 = 96 (high-block Greek XOR case jump); single Greek family vs 4 Latin descendants U/V/W/Y",
        "concrete_picture": "Where Latin split archaic Waw/Upsilon into four separate letters (`U, V, W, Y`), Greek kept one 2-glyph case family `Υ/υ` (`933` and `965`, `965 ^ 933 = 96`), requiring exact codepoint metadata to separate lowercase `υ` from italic confusable `ν` (`U+03BD`).",
    },
    "GR-phi": {
        "scene": "interaction_constitution:holonomy_not_emission",
        "state_tuple": "(n, k) in ops Phi/phi, holonomy_not_emission (|K| = 4), & 1-gen (Q, u^c, d^c, L, e^c, Phi) Higgs-Yukawa signs",
        "role_coordinate": "O(Phi; n, k) = phi(k) for k | n; flux phi = L*i; Yukawa sign quotient 8 -> 4 onto {1, (-1)^(3B), (-1)^L, (-1)^F}",
        "role_variation": "E = 0 on holonomy_not_emission; Yukawa invariance cuts 2^6 = 64 signs to 8, and SU(2)_L center (-1,1,1,-1,1,-1) quotients 8 -> 4",
        "concrete_picture": "In coupled coils `L = [[3,1],[1,3]]`, flux linkage `phi = L*i` resolves `+-i` and coil-swap aliases (`det L = 8`); in the 1-generation Higgs–Yukawa sector `(Q, u^c, d^c, L, e^c, Phi)`, imposing cubic Yukawa parity checks **first** cuts `2^6 = 64` field signs to `8`, and quotienting next by the gauged `SU(2)_L` center `(-1, 1, 1, -1, 1, -1)` leaves the 4-element global Klein-four group `{1, (-1)^(3B), (-1)^L, (-1)^F}`.",
    },
    "GR-chi": {
        "scene": "interaction_constitution:finite_return",
        "state_tuple": "x in {0..15} in op chi; (k,a,b) in finite_return; y_n = g + v_n in grounded_harmonic_offset",
        "role_coordinate": "O(chi; x) = (-1)^x in {+1, -1}; signed incidence chi_m(u, h) = 2*kappa_m(u, h) - 1",
        "role_variation": "Splits {0..15} into two equal 8-element parity cosets (D = 2*8 - 16 = 0 balanced contrast, U = 7 -> 0)",
        "concrete_picture": "Parity character `chi(x) = (-1)^x` splits `{0..15}` into two perfectly balanced 8-element halves (`|H| = 8, E = 8, D = 0`), discarding the 3-bit quotient `floor(x/2)` until `x` is supplied — and in harmonic series `y_n = g + v_n`, `(d_2 + d_0)/(2*d_1)` extracts `chi` free of ground offset `g`.",
    },
    "GR-psi": {
        "scene": "interaction_constitution:quantum_context_return",
        "state_tuple": "(x, b) in {0..7} x {0, 1} in op psi (|K| = 16) & Bloch state (x, y, z) (|K| = 7)",
        "role_coordinate": "O(psi; x, b) = 2*x + b (bijective dyadic shift-and-append, U = 0) paired with LSB b",
        "role_variation": "divmod(2*x + b, 2) = (x, b) (injective primary U = 0, while Obs 2 b has |H(f)| = 8 parity fibers)",
        "concrete_picture": "Dyadic shift-and-append `psi(x, b) = 2*x + b` packs a 3-bit quotient `x in {0..7}` and parity bit `b in {0, 1}` into `{0..15}` with zero collisions (`U = 0` everywhere), reversing Euclidean `divmod(n, 2)` without losing a single bit.",
    },
    "GR-omega": {
        "scene": "interaction_constitution:quantum_context_return",
        "state_tuple": "n in {1..24} in op omega, Schur baths K_2 = [[3,1],[1,2]] vs K_8 = [[9/2,4],[4,8]], & 2-plane lens A = I - U_1 - U_2 + b*U_2*U_1",
        "role_coordinate": "O(omega) = sum_{p|n} [v_p(n)>0]; K_eff = A - B*D^(-1)*B^T = 5/2 vs Volterra M(t); lens curl A - A^T = b*[U_2, U_1]",
        "role_variation": "K_2 and K_8 share static K_eff = 5/2 yet separate dynamically via M_2(t) = e^(-2t) vs M_8(t) = 16*e^(-8t); [U_2, U_1] != 0",
        "concrete_picture": "Counting distinct primes `omega(n)` pools prime powers until `((p, v_p(n)))` is read; in coupled oscillators, `K_2 = [[3,1],[1,2]]` and `K_8 = [[9/2,4],[4,8]]` share identical static Schur stiffness `K_eff = 5/2` at rest (`omega = 0`) yet separate in motion via Volterra memory `e^(-2t)` vs `16*e^(-8t)`, and in two-plane gravitational lensing `A = I - U_1 - U_2 + b*U_2*U_1`, ray-ordered shear non-commutativity generates exact image-rotation curl `A - A^T = b*[U_2, U_1]`.",
    },

    # --- 3. SIX TECHNICAL GREEK VARIANTS (VAR-*) ---
    "VAR-epsilon": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "('ϵ', 1013) in glyph_multiplex_rows (|K| = 117; U+03F5 lunate epsilon)",
        "role_coordinate": "O(VAR-epsilon) = ('variant-of', 'GR-epsilon') (singleton U = 0 null-case-alias fiber)",
        "role_variation": "No uppercase partner exists (|H(p)| = 1, U = 0); NFKC folding U+03F5 -> U+03B5 inflates |H| from 1 to 3",
        "concrete_picture": "Lunate `ϵ` (`U+03F5`) has no uppercase twin of its own (`|H(p)| = 1, U = 0`, zero case aliases), letting formulas use `ϵ` for set/syndrome membership alongside standard `ε` (`U+03B5`) for tolerance unless Unicode `NFKC` folding collapses both together.",
    },
    "VAR-theta": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "('ϑ', 977) in glyph_multiplex_rows (|K| = 117; U+03D1 script theta)",
        "role_coordinate": "O(VAR-theta) = ('variant-of', 'GR-theta') (singleton U = 0 null-case-alias fiber)",
        "role_variation": "No uppercase partner exists (|H(p)| = 1, U = 0); separates Chebyshev/Jacobi vartheta from polar angle theta",
        "concrete_picture": "Curly `ϑ` (`U+03D1`) stands alone without an uppercase partner (`U = 0`), allowing number theory and elliptic-function texts to write Chebyshev `ϑ(x)` right beside polar angle `θ` (`U+03B8`) without symbol collision.",
    },
    "VAR-kappa": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "('ϰ', 1008) in glyph_multiplex_rows (|K| = 117; U+03F0 cursive varkappa)",
        "role_coordinate": "O(VAR-kappa) = ('variant-of', 'GR-kappa') (singleton U = 0 null-case-alias fiber)",
        "role_variation": "No uppercase partner exists (|H(p)| = 1, U = 0); separates magnetic susceptibility varkappa from curvature kappa",
        "concrete_picture": "Cursive `ϰ` (`U+03F0`) occupies a singleton `U = 0` branch distinct from `κ/Κ` (`GR-kappa`), keeping constitutive susceptibility `ϰ` separate from geometric curvature or `[7,4,3]` codeword projection `κ`.",
    },
    "VAR-pi": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "('ϖ', 982) in glyph_multiplex_rows (|K| = 117; U+03D6 omega-like varpi)",
        "role_coordinate": "O(VAR-pi) = ('variant-of', 'GR-pi') (singleton U = 0 null-case-alias fiber)",
        "role_variation": "No uppercase partner exists (|H(p)| = 1, U = 0); separates celestial longitude/lemniscate varpi from pi and omega",
        "concrete_picture": "Curled `ϖ` (`U+03D6`) resembles `ω` visually yet belongs by codepoint lineage to `('variant-of', 'GR-pi')` (`U = 0`), letting celestial mechanics and fluid dynamics write longitude of perihelion `ϖ` without colliding with `π = 3.14159...` or angular speed `ω`.",
    },
    "VAR-rho": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "('ϱ', 1009) in glyph_multiplex_rows (|K| = 117; U+03F1 tailed varrho)",
        "role_coordinate": "O(VAR-rho) = ('variant-of', 'GR-rho') (singleton U = 0 null-case-alias fiber)",
        "role_variation": "No uppercase partner exists (|H(p)| = 1, U = 0); avoids homograph confusion with Latin 'p' and density rho",
        "concrete_picture": "Tailed `ϱ` (`U+03F1`) forms a singleton `U = 0` branch alongside `ρ/Ρ` (`GR-rho`), preventing handwritten or typeset formulas from confusing charge/spectral density `ρ` with momentum `p` or metric distance `ϱ`.",
    },
    "VAR-phi": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "('ϕ', 981) in glyph_multiplex_rows (|K| = 117; U+03D5 straight-stroke phi)",
        "role_coordinate": "O(VAR-phi) = ('variant-of', 'GR-phi') (singleton U = 0 null-case-alias fiber)",
        "role_variation": "No uppercase partner exists (|H(p)| = 1, U = 0); separates wave/flux phase U+03D5 from Euler totient U+03C6",
        "concrete_picture": "Straight-stroke `ϕ` (`U+03D5`) and loopy `φ` (`U+03C6`) are swapped by TeX (`\\phi` vs `\\varphi`) and collapsed by `NFKC`: keeping `VAR-phi` as its own `U = 0` codepoint branch preserves the distinction between electromagnetic phase `ϕ` and Euler's totient `φ(n)`.",
    },

    # --- 4. TWELVE NUMERALS & RADIX DILATIONS ---
    "DIGIT-0": {
        "scene": "interaction_constitution:empty_source_not_zero",
        "state_tuple": "(kind, x) in empty_source_not_zero (|K| = 5) & 12-bit closure lattice apex 0xFFF",
        "role_coordinate": "O(0) = ('solutions', (0,)) on x^2 = 0 (valid balanced zero != empty () != undefined)",
        "role_variation": "'0' (0x30) ^ 'O' (0x4F) == 0x7F; gcd(m, b) - 1 = 0 seam witness when m and b are coprime",
        "concrete_picture": "Solving `x^2 = 0` returns a genuine number `0` (`('solutions', (0,))`), whereas `x^2 = -1` over `R` returns an empty set `()` and `1/0` is `undefined`: numeral `0` is a precise balance point on the number line, never a synonym for missing or invalid data.",
    },
    "DIGIT-1": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "('1', 49) in glyph_multiplex_rows (|K| = 117) & Carry + Remainder + 1 = b_1 (at d = b - 1)",
        "role_coordinate": "O(1) = ('numeral', 1) (null case-alias U = 0); unit increment q(x+1) - q(x) in {0, 1} for b <= m",
        "role_variation": "'1' (0x31) ^ 'N' (0x4E) == 0x7F; complement transfer n(z) = -1 - z derives +1 = -(-1)",
        "concrete_picture": "Unlike letters `'A'/'a'` that come in uppercase/lowercase pairs (`U = 1`), numeral `'1'` (`0x31`) has no case twin (`|H(p)| = 1, U = 0`) — and in radix `b`, adding unit `+1` across the wall `b - 1 -> b` carries into the next place `10_b`.",
    },
    "DIGIT-2": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "('2', 50) in glyph_multiplex_rows (|K| = 117) & dyadic split x = 2*q_2(x) + r_2(x)",
        "role_coordinate": "O(2) = ('numeral', 2) (U = 0); W = 2^L binary run scale & signed step chi = 2*kappa - 1",
        "role_variation": "'2' (0x32) ^ 'M' (0x4D) == 0x7F; between x and n(x) = -1 - x, exactly one is divisible by 2",
        "concrete_picture": "Numeral `'2'` (`0x32`, singleton `U = 0` in `alphabet_encoding_return`) is the minimal non-unary radix: every integer `x` and its complement `-1 - x` have opposite parity mod `2`, splitting every coordinate into quotient `floor(x/2)` and parity bit `x mod 2`.",
    },
    "DIGIT-3": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "('3', 51) in glyph_multiplex_rows (|K| = 117), Fano line weight 3 & ternary gain M = 3^k",
        "role_coordinate": "O(3) = ('numeral', 3) (U = 0); 1st omitted value floor(10*x/7) not-attained {3, 6, 9} & M = 3^k",
        "role_variation": "'3' (0x33) ^ 'L' (0x4C) == 0x7F; 3 = 2 - (-1) emerges from complement-transfer on odd steps",
        "concrete_picture": "Numeral `'3'` (`0x33`, singleton `U = 0` without case twins) marks both the minimum 3-point line of the Fano `[7,4,3]` code and the first skipped integer in `{floor(10*x/7) : x = 0..6} = {0, 1, 2, 4, 5, 7, 8}` (`3` and `6` are never hit).",
    },
    "DIGIT-4": {
        "scene": "interaction_constitution:admission_joint_parameters",
        "state_tuple": "(k, a, b) in {0..3} x {0, 1}^2 (|K| = 4 = 2^2) & couple torque sum_{v in {0,1}^L} C(v) = L * 4^(L-1)",
        "role_coordinate": "O(4; k, a, b) = (a, b) across 4 = 2 x 2 independent states; [7,4,3] message dimension k = 4",
        "role_variation": "'4' (0x34) ^ 'K' (0x4B) == 0x7F; sum_{v in {0,1}^L} (2^L - 3^wt(v)) = 4^L - (1+3)^L = 0",
        "concrete_picture": "`4 = 2 x 2` is the smallest composite square (`admission_joint_parameters`, `|K| = 4, |N(R)| = 0`), the 4-bit message dimension generating `2^4 = 16` Hamming codewords, and the exact base `4^L = (1 + 3)^L` balancing binary `2^(2L)` against ternary sums `sum 3^wt(v)`.",
    },
    "DIGIT-5": {
        "scene": "interaction_constitution:empty_source_not_zero",
        "state_tuple": "(kind, x) in empty_source_not_zero (|K| = 5) & Midy midpoint 4 + 5 = 9",
        "role_coordinate": "O(5; kind, x) = 5-state typed outcome carrier separating (), undefined, outside-domain, (0,), and (-1, 1); 10^(-1) === 5 (mod 7)",
        "role_variation": "'5' (0x35) ^ 'J' (0x4A) == 0x7F; Boolean solvability pools 3 unsolvable states (U = 2) and 2 inhabited states (U = 1) across |K| = 5",
        "concrete_picture": "Across the 5-state domain `empty_source_not_zero` (`|K| = 5`), raw boolean solvability splits the 5 inputs into `2` inhabited cases (`x^2 = 0`, `x^2 = 1`) and `3` distinct non-attained cases (`()`, `undefined`, `outside-domain`), while modulo `7` multiplication by `5` inverts decimal scaling by `10` (`10 * 5 === 1 mod 7`).",
    },
    "DIGIT-6": {
        "scene": "magnetic:electromagnetic_gauge_transport",
        "state_tuple": "gauge transport states (|K| = 6) & full reptend length ord_7(10) = 7 - 1 = 6",
        "role_coordinate": "O(6) = loop-invariant holonomy across |K| = 6 gauge states; 2nd omitted value in {3, 6, 9}",
        "role_variation": "'6' (0x36) ^ 'I' (0x49) == 0x7F; symmetric design uniqueness q^r - q = 6 <=> (q,r) in {(2,3),(3,2)}",
        "concrete_picture": "`6 = 2 * 3 = 7 - 1` is simultaneously the 6-digit cyclic period of `1/7 = 0.142857...`, the 6 gauge-transport states where node shifts cancel along edges, and the unique parameter `q^r - q = 6` selecting `[7,4,3]_2` and `[4,2,3]_3`.",
    },
    "DIGIT-7": {
        "scene": "interaction_constitution:quantum_context_return",
        "state_tuple": "7-point Bloch cross (|K| = 7), [7,4,3] Fano locus, & orbit (128, 81, 7, 5, 73)",
        "role_coordinate": "O(7) = 7 nonzero syndromes of PG(2, 2), first full-reptend prime m = 7 in base 10",
        "role_variation": "'7' (0x37) ^ 'H' (0x48) == 0x7F; Three-Rulers witness 73 = 128*5 - 81*7 = 47*7 - 128*2 = 47*5 - 81*2",
        "concrete_picture": "`7 = 2^3 - 1` unites the 7 points and 7 lines of the Fano plane `[7,4,3]`, the 7-state Bloch tomography cross (`E_12 = 0`), the first base-10 full-reptend prime `1/7`, and the canonical length-7 lever witness `(W,M,u,v,C) = (128,81,7,5,73)`.",
    },
    "DIGIT-8": {
        "scene": "interaction_constitution:passive_storage_balance",
        "state_tuple": "(q, p) in {-2..2}^2 in passive_storage_balance (|K| = 25, max |H(p)| = 8) & [8,4,4] extended parity cube",
        "role_coordinate": "O(8; q, p) = 8-state energy shell {(+-1, +-2), (+-2, +-1)} at (q^2 + p^2)/2 = 5/2 & [8,4,4] block length 8",
        "role_variation": "'8' (0x38) ^ 'G' (0x47) == 0x7F; damped velocity (p, -q - p) resolves all 8 shell states (U = 7 -> 0); (-8)^4 = 4096",
        "concrete_picture": "In `passive_storage_balance` (`|K| = 25`), stored energy `(q^2 + p^2)/2 = 5/2` groups 8 lattice points `(+-1, +-2), (+-2, +-1)` into one dihedral shell (`|H(p)| = 8, U = 7`) resolved by velocity `(p, -q - p)`, while an overall parity bit extends `[7,4,3]` to the self-dual `[8,4,4]` block of width `8`.",
    },
    "DIGIT-9": {
        "scene": "interaction_constitution:regular_lift_counterexample",
        "state_tuple": "t in {-4..4} (|K| = 9) & decimal wall b - 1 = 9 in 999999 = 7 * 142857",
        "role_coordinate": "O(9) = 9-state singular lift carrier & decimal nine's-complement wall 9 - d",
        "role_variation": "'9' (0x39) ^ 'F' (0x46) == 0x7F (decimal ceiling '9' mirrors hexadecimal ceiling 'F')",
        "concrete_picture": "Decimal ceiling `'9'` (`0x39`) pairs under 7-bit complement `0x7F` directly with hexadecimal ceiling `'F'` (`0x46`), while cyclic reptend `142857` splits into half-period complements `142 + 857 = 999` against the all-nines wall `10^3 - 1`.",
    },
    "NUM-HEX-BRIDGE": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "16-slot display strings '123456789ABCDEF0' vs '123456789ABCDEFG' & 4-bit nibbles {0..15}",
        "role_coordinate": "O(HEX; slot) = hex_value in {0..15} on '0'..'F' vs ('undefined', 'not-a-hexadecimal-digit') on 'G'",
        "role_variation": "Separates 0-based slot index (0..15) from numeric value (1..15, 0) and out-of-radix sentinel 'G'",
        "concrete_picture": "Compare the two 16-character rulers `123456789ABCDEF0` and `123456789ABCDEFG`: slots `0..14` carry hex digits `1..F`, while at slot `15` `'0'` wraps mod `16` whereas `'G'` flags out-of-radix overflow — proving slot position is not numeric value.",
    },
    "NUM-REPTEND-RADIX": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "(m, b, x) with b*r_k = m*d_k + r_{k+1} & Fermat quotient W = (b^(p-1) - 1) / p",
        "role_coordinate": "O(REPTEND; m, b, r) = (floor(b*r/m), (b*r) mod m) generating cyclic reptend digits d_k",
        "role_variation": "Midy complement d_k + d_{k+L/2} = b - 1 when p | (b^(L/2) + 1); prime-power lift decouples iff k <= v_p(W)",
        "concrete_picture": "Long division of `1/7` in base `10` runs a 6-state remainder automaton `r -> (10*r) mod 7` (`1->3->2->6->4->5->1`) emitting digits `floor(10*r/7) = 1,4,2,8,5,7` (`U = 0` on `'0'` in `alphabet_encoding_return`, paired with `a(n)` least-base index sequence).",
    },

    # --- 5. TWENTY SYMBOLIC OPERATORS (OP-*) ---
    "OP-PAREN": {
        "scene": "interaction_constitution:join_projection_order",
        "state_tuple": "(k, a, b) in join_projection_order (|K| = 5), All-Splits cuts (a)(b), & affine centering (R(x) - beta)",
        "role_coordinate": "O(PAREN; expr) = explicit evaluation-tree grouping; Delta_r = Delta_a + Delta_b + mu_a*eta + mu_b*xi",
        "role_variation": "'(' ^ 'W' == 0x7F, ')' ^ 'V' == 0x7F; centering (R(x) - beta) first prevents 880/1023 uncentered product defects",
        "concrete_picture": "Moving parentheses from `(project(R)) join (project(S))` (`9` pairs) to `project(R join S)` (`5` pairs) eliminates `4` phantom rows, while enclosing `(R(x) - beta)` **first** before multiplying prevents the `880 / 1,023` uncentered affine product failures across reptend blocks.",
    },
    "OP-MINUS": {
        "scene": "magnetic:common_reference_return",
        "state_tuple": "(signal, reference, path) in common_reference_return (|K| = 125) & prefix-conjugated ~CROSS(M,0,M,0; ~a, b)",
        "role_coordinate": "O(MINUS; sig, ref, path) = sig - ref - path; modular sub ~ADD(~a, b) & centering R(x) - beta",
        "role_variation": "'-' (0x2D) ^ 'R' (0x52) == 0x7F; common shift cancels in sig - ref - path (U <= 18); centering precedes product",
        "concrete_picture": "In `common_reference_return` (`|K| = 125`), `signal - reference - path` cancels common-mode shifts (`U <= 18`) until `(signal, reference)` pins ground; in 16-op prefix-carry logic, complementing `~a` **first** realizes `(a - b) mod 2^w = ~ADD(~a, b)` without an extra `+1` ripple.",
    },
    "OP-PLUS": {
        "scene": "interaction_constitution:linear_elimination",
        "state_tuple": "(z1, z2) in {-2..2}^2 (|K| = 25), u + v = 2*(u & v) + (u ^ v), & CROSS(M, 0, M, 0; a, b)",
        "role_coordinate": "O(PLUS; z1, z2) = z1 + z2; prefix-carry sum (a ^ b) ^ (carry(a, b) << 1) with wt(u ^ v) pair orientation bits",
        "role_variation": "'+' (0x2B) ^ 'T' (0x54) == 0x7F; ker(z1 + z2) has 5 states; s = u & (u ^ v) recovers ordered (u, v) from (u & v, u ^ v)",
        "concrete_picture": "Adding `z1 + z2 = 0` on `{-2..2}^2` pools five counter-flowing pairs (`U = 4`) until `z1 - z2` is read; in binary, propagating prefix carry `C` **first** unifies modular addition `CROSS(M, 0, M, 0)` with all Boolean gates, and ordered-pair recovery from `(u & v, u ^ v)` needs only `wt(u ^ v)` bits.",
    },
    "OP-STAR": {
        "scene": "interaction_constitution:port_dual_transport",
        "state_tuple": "(e, f, s) in port_dual_transport (|K| = 75), 1023-pair affine transport, & 7680-pair cyclotomic P(u)*P(v)",
        "role_coordinate": "O(STAR; e, f, s) = e * f; divmod((b*x)*(b*y), p) & cyclotomic overlap P(u)*P(v) = P(u ^ v)*P(u & v)^2",
        "role_variation": "'*' (0x2A) ^ 'U' (0x55) == 0x7F; 0*f = 0 scale gauge |H(Omega)| = 3; uncentered affine product fails on 880/1023 pairs",
        "concrete_picture": "Bilinear product `e * f` hides reciprocal scale `(e/s)*(s*f)` and leaves a 3-state scale gauge at `(0, 0, s)`; across `1,023` reptend-block pairs, multiplying affine records before centering fails on `880 / 1,023` nonzero pairs, while subset products obey `P(u)*P(v) = P(u ^ v)*P(u & v)^2` across all `7,680` cyclotomic pairs (`b = 2..31`).",
    },
    "OP-SLASH": {
        "scene": "interaction_constitution:action_coefficient_return",
        "state_tuple": "(m, k, q, u) for m*x + k*q = u (|K| = 54) & Euclidean quotient floor(b*x / m)",
        "role_coordinate": "O(SLASH; m, k, q, u) = (u - k*q) / m for m != 0 else ('all-real' if u == k*q else 'empty')",
        "role_variation": "'/' (0x2F) ^ 'P' (0x50) == 0x7F; singular divisor m = 0 drops rank from unique point to empty or full line",
        "concrete_picture": "Dividing `(u - k*q) / m` gives one exact ratio whenever `m != 0`, whereas at the singular divisor `m = 0` division bifurcates sharply into `'empty'` (`u != k*q`, inconsistent) or `'all-real'` (`0/0`, unpinned 1D gauge line).",
    },
    "OP-AMPERSAND": {
        "scene": "interaction_constitution:admission_joint_parameters",
        "state_tuple": "(k, a, b) in admission_joint_parameters (|K| = 4, |N(R)| = 0), G = u & v, & orientation s = u & (u ^ v)",
        "role_coordinate": "O(AMP; u, v) = u & v (fiber intersection H_a intersect H_b, carry generator G, & squared overlap P(u & v)^2)",
        "role_variation": "'&' (0x26) ^ 'Y' (0x59) == 0x7F; 2*(u & v) = (u + v) - (u ^ v); wt(u ^ v) bits s = u & (u ^ v) orient (u, v)",
        "concrete_picture": "Bitwise `&` tests shared-occurrence presence (`H_a intersect H_b` on the `2 x 2` free product `|N(R)| = 0`), defines carry generator `G = u & v` in `CROSS(Lp, Lg, Lc, Ln)` and `P(u & v)^2` across `7,680` cyclotomic pairs, and restricts ordered-pair orientation `s = u & (u ^ v)` to `wt(u ^ v)` bits.",
    },
    "OP-CARET": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "(x, y) in F_2^w, 117-glyph case flip ('a' ^ 'A' = 0x20), & Schreier zipper kappa_r(s, t) = ell_r(s) ^ ell_r(t) ^ ell_r(s ^ t)",
        "role_coordinate": "O(CARET; x, y) = x ^ y (propagate mask P in CROSS, symmetric difference, & multi-hop Fano-line zipper)",
        "role_variation": "'^' (0x5E) ^ '!' (0x21) == 0x7F; drops carry overlap 2*(x & y); kappa_r closes 4680/4680 associator triples (r = 1..4)",
        "concrete_picture": "XOR `^` toggles bits reversibly (`'a' ^ 'A' = 0x20` on `alphabet_encoding_return` and `0x7F ^ '^' = '!'`), defines propagate mask `P = a ^ b` in `CROSS(Lp, Lg, Lc, Ln)`, and zips multi-hop Hamming coset leaders via `kappa_r(s, t) = ell_r(s) ^ ell_r(t) ^ ell_r(s ^ t)` when running syndrome `S_{i-1}` is accumulated first.",
    },
    "OP-PERCENT": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "('%', 37) in glyph_multiplex_rows (|K| = 117) & Euclidean remainder r_m(x) = x - m*floor(x/m)",
        "role_coordinate": "O(PERCENT; x, m) = x mod m in {0..m-1} (cyclic residue projection & singleton operator glyph U = 0)",
        "role_variation": "'%' (0x25) ^ 'Z' (0x5A) == 0x7F; ker(mod m) = m*Z is retained by floor quotient q_m(x) = floor(x/m)",
        "concrete_picture": "Modular reduction `x % m` projects integers onto the `m`-state cycle `{0..m-1}` while omitting winding count `floor(x/m)`; in `alphabet_encoding_return` (`|K| = 117`), `'%'` (`0x25`) occupies a caseless singleton fiber (`U = 0`) and pairs with `'Z'` (`0x5A`) under `0x7F` complementation.",
    },
    "OP-BANG": {
        "scene": "interaction_constitution:empty_source_not_zero",
        "state_tuple": "(kind, x) in empty_source_not_zero (|K| = 5) & carrier complement K \\ H(x; J)",
        "role_coordinate": "O(BANG; H, K) = K \\ H (declared-domain complement, distinct from 0x7F ^ c and empty ())",
        "role_variation": "'!' (0x21) ^ '^' (0x5E) == 0x7F; separates boolean False, empty fiber (), undefined, and numeric 0",
        "concrete_picture": "Negation `!` depends on its declared universe `K`: flipping a 7-bit register (`0x7F ^ c`) stays inside `128` codes, whereas excluding non-matching states `K \\ H` in `empty_source_not_zero` separates admissible `0` from empty and undefined inputs.",
    },
    "OP-QUESTION": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "('?', 63) in glyph_multiplex_rows (|K| = 117) & subset probe O(J; -) -> (U(x; J), E(x; J))",
        "role_coordinate": "O(QUESTION; x, J) = (U(x; J), E(x; J)) testing whether observation subset J isolates x (U = 0)",
        "role_variation": "'?' (0x3F = 0b0111111) ^ '@' (0x40 = 0b1000000) == 0x7F; separates U = 0 caseless glyphs from U = 1 letter case pairs",
        "concrete_picture": "In ASCII, `'?'` (`0x3F = 0b0111111`) sets all 6 lower query bits against apex `'@'` (`0x40 = 0b1000000`); on `alphabet_encoding_return` (`|K| = 117`), querying Observation 1 separates caseless singletons (`U = 0`, including `'?'`) from 2-state letter case fibers (`U = 1`) requiring codepoint disambiguation.",
    },
    "OP-COMMA": {
        "scene": "interaction_constitution:admission_joint_parameters",
        "state_tuple": "(k, a, b) in admission_joint_parameters (|K| = 4, |N(R)| = 0) & pair orientation s = u & (u ^ v)",
        "role_coordinate": "O(COMMA; a, b) = (a, b) (shared-source tuple pairing H_a intersect H_b & wt(u ^ v)-bit slot orientation)",
        "role_variation": "',' (0x2C) ^ 'S' (0x53) == 0x7F; (0, 1) != (1, 0); u = h ^ s, v = h ^ (k ^ s) on h = u & v, k = u ^ v",
        "concrete_picture": "Writing `(a, b)` with `,` keeps slots ordered (`(0, 1) != (1, 0)`) and intersects `H_a intersect H_b` on shared occurrences first; for binary pairs `(u, v)`, symmetric invariants `(h, k) = (u & v, u ^ v)` require only `wt(k)` bits `s = u & k` to orient `(u, v)`.",
    },
    "OP-COLON": {
        "scene": "interaction_constitution:admission_joint_parameters",
        "state_tuple": "(domain:scene_name) & projective ratio (a : b) on admission_joint_parameters (|K| = 4)",
        "role_coordinate": "O(COLON; x, T) = (x : T) (explicit domain/type binding & homogeneous ratio)",
        "role_variation": "':' (0x3A) ^ 'E' (0x45) == 0x7F; binds namespace:scene so symbol 'C' never floats without its carrier K",
        "concrete_picture": "In `interaction_constitution:admission_joint_parameters` or `q : K -> I_p`, the colon `:` binds an expression to its declared domain and codomain up front so two identically spelled letters (`C` capacitance vs `C` binomial) never collide.",
    },
    "OP-NORM-SCENE": {
        "scene": "interaction_constitution:linear_elimination",
        "state_tuple": "(z1, z2) in {-2..2}^2 in linear_elimination (|K| = 25, M(x) = 24) & arbitrary scene carrier K",
        "role_coordinate": "O(NORM; x, J) = (U(x; J)/M(x), E(x; J)/M(x)) with U/M + E/M = 1 for M(x) = |K| - |H(Omega; x)| > 0",
        "role_variation": "Divides raw counts (U, E) by resolvable span M(x), mapping z1 + z2 = 0 (U=4, E=20) to (1/6, 5/6) and corners to (0, 1)",
        "concrete_picture": "In `linear_elimination` (`|K| = 25, M = 24`), `z1 + z2 = -4` has `(U, E) = (0, 24)` while `z1 + z2 = 0` has `(U, E) = (4, 20)`: dividing by resolvable span `M(x) = |K| - |H(Omega; x)|` maps every state and scene onto the common unit partition `U/M + E/M = 1` (`0 + 1` vs `1/6 + 5/6`).",
    },
    "OP-LT": {
        "scene": "interaction_constitution:thermochemical_sign",
        "state_tuple": "('thermal', T_h, T_c, k) U ('chemical', fwd, bwd) in thermochemical_sign (|K| = 244) & prefix cone {x < y}",
        "role_coordinate": "O(LT; x, y) = [x < y] in {0, 1} (strict inward order T_h < T_c, reverse flux fwd < bwd, & bra <u|)",
        "role_variation": "'<' (0x3C) ^ 'C' (0x43) == 0x7F; trichotomy [x < y] + [x == y] + [x > y] = 1 separates reverse branch T_h < T_c from equilibrium",
        "concrete_picture": "In `thermochemical_sign` (`|K| = 244`), unsigned entropy production `(T_h - T_c)^2 / (T_h*T_c)` merges `T_h < T_c` with `T_h > T_c`; strict `<` isolates the reverse thermal cone `T_h < T_c` and modular prefix `r < m - h` without touching the equilibrium diagonal `x == y`.",
    },
    "OP-GT": {
        "scene": "interaction_constitution:thermochemical_sign",
        "state_tuple": "('thermal', T_h, T_c, k) U ('chemical', fwd, bwd) in thermochemical_sign (|K| = 244) & upper cone {x > y}",
        "role_coordinate": "O(GT; x, y) = [x > y] = [y < x] (strict forward drive T_h > T_c, fwd > bwd, & ket |v>)",
        "role_variation": "'>' (0x3E) ^ 'A' (0x41) == 0x7F; signed direction (T_h > T_c) - (T_h < T_c) in {-1, 0, +1} breaks T_h <-> T_c symmetry",
        "concrete_picture": "In `thermochemical_sign` (`|K| = 244`), subtracting `[T_h < T_c]` from `[T_h > T_c]` records the exact directional sign `sgn(T_h - T_c) in {-1, 0, +1}` omitted by scalar dissipation, while ASCII complements `'>' ^ 'A' = 0x7F` and `'<' ^ 'C' = 0x7F` bracket `'=' ^ 'B' = 0x7F`.",
    },
    "OP-PIPE": {
        "scene": "interaction_constitution:quantum_gram_bound",
        "state_tuple": "(u, v) in quantum_gram_bound (|K| = 36) & divisibility [d | n] / bitwise union x | y",
        "role_coordinate": "O(PIPE; u, v) = (|u|^2, |v|^2) norm bars in |<u, v>|^2 <= |u|^2*|v|^2, bitwise OR x | y, & divisibility [d | n]",
        "role_variation": "'|' (0x7C) ^ 0x03 (ETX) == 0x7F; norm bars |u|^2 erase complex phase (U <= 7) until inner product <u, v> is adjoined",
        "concrete_picture": "Vertical bar `|` carries distinct structural roles disambiguated by context: norm magnitude bars `(|u|^2, |v|^2)` in `quantum_gram_bound` (`|K| = 36`, where `|<u, v>|^2 <= |u|^2 * |v|^2`), bitwise union `x | y`, conditional restriction `f|_H`, and exact integer divisibility `d | n`.",
    },
    "OP-EQUAL": {
        "scene": "magnetic:section_independent_calibration",
        "state_tuple": "(s0, s1, s2) in section_independent_calibration (|K| = 32) & kernel equivalence Eq(q) = {(x, y) : q(x) == q(y)}",
        "role_coordinate": "O(EQUAL; lhs, rhs) = [lhs - rhs == 0] (standing balance criterion lhs - rhs = 0 modulo ker(q))",
        "role_variation": "'=' (0x3D) ^ 'B' (0x42) == 0x7F; s(2) - s(0) = (s(2) - s(1)) + (s(1) - s(0)) equates 2 intermediate sections (U = 1) at every state",
        "concrete_picture": "In `section_independent_calibration` (`|K| = 32`), net difference `s(2) - s(0)` equals `(s(2) - s(1)) + (s(1) - s(0))` across distinct intermediate choices `s(1)` (`U = 1`): equality `q(x) = q(y)` asserts standing balance `lhs - rhs = 0` modulo `ker(q)`, not identity in `K`.",
    },
    "OP-DOT": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "('.', 46) in glyph_multiplex_rows (|K| = 117) & radix seam floor(b*x/m) . d_1 d_2 ...",
        "role_coordinate": "O(DOT; m, b, x) = floor(b*x/m) . d_1 d_2 ... (0D radix seam separating integer Q from fractional R; U = 0 glyph)",
        "role_variation": "'.' (0x2E) ^ 'Q' (0x51) == 0x7F; inner product u . v = 0 certifies orthogonality without forcing v = 0",
        "concrete_picture": "In `alphabet_encoding_return` (`|K| = 117`), `'.'` (`0x2E`, singleton `U = 0`) is the exact 7-bit complement of `'Q'` (`0x51`): in `10/7 = 1.428571...`, the radix dot stands at the 0D seam between integer floor quotient `1 = floor(10/7)` on the left and the cycling remainder stream on the right.",
    },
    "OP-SEMICOLON": {
        "scene": "magnetic:nonlinear_feedforward_composes",
        "state_tuple": "('direct' vs 'split', start, 2*step) in nonlinear_feedforward_composes (|K| = 30) & Delta(F; p, d)",
        "role_coordinate": "O(SEMICOLON; params, vars) = Delta(G; F(p), Delta(F; p, d)) sequencing stage S1 ; S2 across displaced basepoint F(p)",
        "role_variation": "';' (0x3B) ^ 'D' (0x44) == 0x7F; endpoint Delta merges direct and two-stage S1 ; S2 routes (U = 1) until intermediate step is logged",
        "concrete_picture": "In `nonlinear_feedforward_composes` (`|K| = 30`), a two-stage sequence `S1 ; S2` (`start -> start + step ; start + step -> start + 2*step`) produces the same net `(Delta lambda, Delta E)` as a single jump (`U = 1`), while in `Delta(F; p, d)` the semicolon separates basepoint `p` from perturbation `d`.",
    },
    "OP-UNDERSCORE-SCRIPT": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "('_', 95) & subscript/superscript address pair x_i^k across glyph_multiplex_rows (|K| = 117)",
        "role_coordinate": "O(SUB_SUPER; base, i) = base_i (downward locus/index binding vs upward power x^k)",
        "role_variation": "'_' (0x5F) ^ ' ' (0x20) == 0x7F (visible binding floor '_' mirrors blank ASCII space ' ')",
        "concrete_picture": "Flattening `x_2` and `x^2` into plain text `x2` turns subscript address `x_2` (2nd coordinate) and square `x^2` (`x * x`) into the exact same characters; `'_'` (`0x5F`, complementing space `' '` `0x20`) preserves downward index binding in 1D ASCII.",
    },

    # --- 6. TEN FOUNDATIONAL DOSSIERS ---
    "FOUNDATIONAL-MOD": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "(m, b, x) with x = m*floor(x/m) + r_m(x), r_m(x) in {0..m-1}",
        "role_coordinate": "O(MOD; m, x) = r_m(x) = x - m*floor(x/m); mixed defect sum_{j!=0} Xi(u,v,v+j) = -(r_u - r_v)",
        "role_variation": "ker(r_m) = m*Z (quotient winding restored by Q); cocycle Gamma_m(u,v) = floor((r_u + r_v)/m) in {0, 1}",
        "concrete_picture": "Modular reduction `r_m(x) = x mod m` wraps the infinite integer line around an `m`-state cycle `{0..m-1}`, discarding the `m`-lap count `q_m(x)` while generating the `[0, 1]` carry cocycle `Gamma_m(u, v)` whenever two remainders wrap past `m`.",
    },
    "FOUNDATIONAL-Q": {
        "scene": "interaction_constitution:passive_storage_balance",
        "state_tuple": "(m, b, n, k) across P1 Square Array, P2 Offset Block, P3 Orbit Triangle",
        "role_coordinate": "O(Q; m, b, n) = g(n) = floor(b*n/m) = (b*n - r(n))/m; T = g(n)+g(k), D = g(k)-g(n)",
        "role_variation": "H^T = Q*K = S*D*K; omitted values in {0..W-1} for W > M equal mu = W - M with count floor(mu*x/M)",
        "concrete_picture": "Floor quotient `g(n) = floor(b*n/m)` counts how many full `m`-blocks fit inside `b*n`: its symmetric/antisymmetric pair field `(T, D)` reconstructs `(n, k)` injectively on coprime `(m, b)` and counts numerical-semigroup gaps of `<m, b>`.",
    },
    "FOUNDATIONAL-R": {
        "scene": "interaction_constitution:finite_return",
        "state_tuple": "(k, a, b) in finite_return (|K| = 5) & relational graph R subseteq K x I_1 x I_2",
        "role_coordinate": "O(R; x) = (O_1(x), O_2(x)) in A(R) = (I_1 x I_2) \\ N(R); PRCT R = D - S",
        "role_variation": "'R' (0x52) ^ '-' (0x2D) == 0x7F; cocycle R_{u>>v} = R_v * D_u + S_v * R_u tracks non-commuting composition",
        "concrete_picture": "A relation `R` is the actual table of valid states linking channels `1` and `2`: in `finite_return` (`|K| = 5`), `4` of the `9` marginal combinations are forbidden (`|N(R)| = 4`), and intersecting `H_1` with `H_2` returns each valid state `x`.",
    },
    "FOUNDATIONAL-RESIDUAL": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "('r', 114) in alphabet_encoding_return (|K| = 117), with case family q and a representative s per family",
        "role_coordinate": "Codepoint displacement x - s(q(x)). With the same section the codepoint is s(q(x)) + displacement",
        "role_variation": "'r' (0x72) ^ CR (0x0D) == 0x7F. Relative to R, r has displacement 32. Relative to r, R has displacement -32. Singletons have displacement 0 under either choice",
        "concrete_picture": "At the family of `R` and `r` the codepoints are 82 and 114. Either may represent the family. Displacement zero is possible at either letter, yet their separation of 32 survives every shared choice. A singleton also has displacement zero. The surrounding alternatives distinguish these zeros. The 117 inscriptions need no group operation.",
    },
    "FOUNDATIONAL-OFFSET": {
        "scene": "magnetic:section_independent_calibration",
        "state_tuple": "(x, d, Sigma(x,d), Delta(x,d)) & affine run lever (W, M, C, mu = W - M, c = C/mu)",
        "role_coordinate": "O(OFFSET; x, d) = (g(x+d) + g(x), g(x+d) - g(x)); run dilation x_L - c = (M/W)*(x_0 - c)",
        "role_variation": "Step reversal (x, d) -> (x+d, -d) sends (Sigma, Delta) -> (Sigma, -Delta); couple sum_{v in {0,1}^L} mu(v) = 0",
        "concrete_picture": "Stepping by `+d` and reversing `-d` cancels centered slope discrepancy to `0` (`Delta + (-Delta) = 0`), while across all `2^L` binary parity runs of length `L`, lever masses `mu = 2^L - 3^k` sum to `0` (`4^L - 4^L = 0`) with pure positive torque `L * 4^(L-1)`.",
    },
    "FOUNDATIONAL-ORDER": {
        "scene": "interaction_constitution:join_projection_order",
        "state_tuple": "(project_then_join, join_then_project) on K_join (|K| = 5) & scaling carry q(m,b;x)",
        "role_coordinate": "O(ORDER; x) = join_then_project(x) vs project_then_join(x); q(m,b;x) = b*q(m,1;x) + q(m,b;r(m,1;x))",
        "role_variation": "Commutator defect |project_then_join| - |join_then_project| = 9 - 5 = 4 = |N(R)| phantom pairs",
        "concrete_picture": "Scaling `floor(b*x/m)` is not `b * floor(x/m)` — the order commutator equals the sub-block carry `floor(b*(x mod m)/m)`, just as projecting before joining fabricates `4` phantom pairs absent when joining before projecting.",
    },
    "FOUNDATIONAL-VINCULUM": {
        "scene": "magnetic:magnetic_absolute_scale_return",
        "state_tuple": "(C, L, r, dv) in magnetic_absolute_scale_return (|K| = 81) & Top / Bottom bar",
        "role_coordinate": "O(VINCULUM; C, L, r, dv) = (C*L, C*r, dv, C*dv); V(m, b; x) = floor(b*x/m) & reptend bar",
        "role_variation": "At dv != 0 scale C is unique (U = 0); at apex dv = 0 dynamic current vanishes (|H(p)| = 3, U = 2)",
        "concrete_picture": "A horizontal vinculum bar groups an entire numerator over an entire denominator (`(a + b)/c` vs `a + b/c`) or marks the exact 6-digit repeating period over `0.142857`, while its `V`-valley apex `dv = 0` marks the static calibration seam.",
    },
    "FOUNDATIONAL-NOMINAL": {
        "scene": "magnetic:section_independent_calibration",
        "state_tuple": "(x, d, Delta(x, d)) across all steps d & Motion vs. Rest sentence register checks",
        "role_coordinate": "O(NOMINAL; d) = sum_{x=0}^{m-1} (m*Delta(m, b; x, d) - b*d) = 0 (standing criterion ... = 0)",
        "role_variation": "Separates inside-scene Motion (steps, carries, transfers) from across-scene Rest (standing ... = 0 invariants)",
        "concrete_picture": "Inside a scene, states step, carry, and transfer (Motion register); at the theorem boundary, a nominal equation states the standing relation `sum_{x=0}^{m-1} (m*Delta(x,d) - b*d) = 0` that holds at rest across every step `d` simultaneously.",
    },
    "FOUNDATIONAL-UNDERSCORE": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "('_', 95) in glyph_multiplex_rows (|K| = 117) & open argument slot f( _ )",
        "role_coordinate": "O(UNDERSCORE; f, idx) = (open_slot_functor f(-), subscript_locus x_idx, identifier_join a_b)",
        "role_variation": "'_' (0x5F) ^ ' ' (0x20) == 0x7F: visible floor '_' makes silent blank space ' ' addressable in 1D syntax",
        "concrete_picture": "ASCII space `' '` (`0x20`) splits `flux linkage` into two disconnected tokens, whereas its exact 7-bit bitwise complement `'_'` (`0x5F`, `32 + 95 = 127`) binds `flux_linkage` into one symbol, anchors subscript `x_i`, and marks an explicit open slot `f(_)`.",
    },
    "FOUNDATIONAL-PRESENTATION": {
        "scene": "magnetic:section_independent_calibration",
        "state_tuple": "(s0, s1, s2) in section_independent_calibration (|K| = 32), I - I^T = 0, & 5 2D spatial displacements (16 [8,4,4] states)",
        "role_coordinate": "O(PRESENTATION; expr) = (section_invariant_delta s(2) - s(0), spatial_channels(3x, a/b, x^k, x_i, mask))",
        "role_variation": "'P' (0x50) ^ '/' (0x2F) == 0x7F; strips intermediate section choice s(1) (U = 1 on |K| = 32) and traversal bias (I - I^T = 0)",
        "concrete_picture": "In `section_independent_calibration` (`|K| = 32`), net calibration `s(2) - s(0)` remains invariant across intermediate section choices `s(1)`, while in mathematical syntax, omitting inline 1D operator tokens corresponds to five 2D spatial channels (`3x`, `a/b`, `x^k`, `x_i`, enclosures) with symmetric incidence `I - I^T = 0`.",
    },

    # --- 7. NINETEEN PRESENTATION & INTERROGATIVE DOSSIERS (PRES-01..19) ---
    "PRES-01-ADJACENCY-3X": {
        "scene": "interaction_constitution:port_dual_transport",
        "state_tuple": "(e, f, s) in port_dual_transport (|K| = 75) & adjacent glyph pair AB ('3x', 'xy', '23', U+2062) in [8,4,4] 0001..0011",
        "role_coordinate": "O(PRES-01; A, B) = resolved_juxtaposition_op(type(A), type(B)) conserving bilinear pairing (a/s)*(s*x) = a*x",
        "role_variation": "Zero-width gap '' merges radix 23, product 3x, and application f(x) until typed; e*f in port_dual_transport hides scale s until (e/s, s*f)",
        "concrete_picture": "Zero ink stands between `2` and `3` in `23` (`2*10 + 3`) or `3` and `x` in `3x` (`3 * x`, `U+2062` Invisible Times binding tighter than `/` in `1/2x = 1/(2x)`), while in `port_dual_transport` (`|K| = 75`), juxtaposition product `e * f` conserves `(e/s)*(s*f)` across scale sheets `s`.",
    },
    "PRES-02-SPATIAL-LINE": {
        "scene": "interaction_constitution:action_coefficient_return",
        "state_tuple": "(Top, Bottom) across horizontal bar (m*x + k*q = u, |K| = 54) & [8,4,4] weight-4 coset",
        "role_coordinate": "O(PRES-02; Top, Bottom) = (Top) / (Bottom) with implicit parenthesization of both strata",
        "role_variation": "1D flattening Top/Bottom without parens loses vinculum grouping: (a + b)/c != a + b/c; Bottom = 0 singular",
        "concrete_picture": "Stacking `a + b` vertically above a horizontal fraction bar over `c + d` groups both sums automatically without writing a single parenthesis — a 2D grouping guarantee that breaks the instant you flatten it to `a + b / c + d`.",
    },
    "PRES-03-SUPERSCRIPT-ONE": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "Upward script seat x^k ('1', 49 anchor with U = 0) across power, derivative, dual, contravariant",
        "role_coordinate": "O(PRES-03; base, k) = (power base^k, iterate f^(k), contravariant T^i, transpose A^T)",
        "role_variation": "Same 2D upward shift x^2 vs f^(2) vs dx^2 carries 4 distinct algebraic meanings unless base type is declared",
        "concrete_picture": "Raising `2` half a line higher turns `x2` into `x^2`, yet `x^2` (product `x*x`), `f^2(x)` (`f(f(x))` vs `(f(x))^2`), and tensor `T^2` (contravariant index `2`, not squared) share the exact same upward visual slot.",
    },
    "PRES-04-SUBSCRIPT-ONE": {
        "scene": "interaction_constitution:admission_joint_parameters",
        "state_tuple": "Downward script seat x_i on (k, a, b) (|K| = 4, |N(R)| = 0) across index, base, partial, restriction",
        "role_coordinate": "O(PRES-04; base, i) = (coordinate x_i, radix N_b, partial f_x, fiber restriction H_J)",
        "role_variation": "Separates address/provenance index i from value magnitude x_i (e.g. 101_2 = 5 != 101_10)",
        "concrete_picture": "Dropping `2` half a line lower turns `101` into binary `101_2 = 5` or vector component `x_2`: downward displacement attaches provenance, radix, or coordinate address without altering the algebraic degree of `x`.",
    },
    "PRES-05-OPERATOR-MASK-APERTURE": {
        "scene": "interaction_constitution:ancilla_counterexample",
        "state_tuple": "Enclosing operator mask M[expr] (sqrt, |x|, floor, Tr_B on ancilla_counterexample |K| = 3)",
        "role_coordinate": "O(PRES-05; M, x) = M(x) (norm |x|, floor [x], radical sqrt(x), partial trace Tr_B(rho))",
        "role_variation": "Non-injective aperture M folds signs/phases/ancillas into ker(M) (|-x| = |x|, Tr_B('bell') = Tr_B('classical'))",
        "concrete_picture": "Enclosing `x` inside bars `|x|`, floor brackets `floor(x)`, or partial trace `Tr_B(rho)` acts as a deliberate aperture mask: it extracts an invariant magnitude or marginal while folding sign, fractional part, or Bell entanglement into `ker(M)`.",
    },
    "PRES-06-FIVE-MASKED-BIASES": {
        "scene": "interaction_constitution:empty_source_not_zero",
        "state_tuple": "5 masked notation biases + symmetric co-incidence I - I^T = 0 across empty_source_not_zero (|K| = 5)",
        "role_coordinate": "O(PRES-06; stmt) = deconvolved_statement(implicit_op, domain_guard, zero_vs_empty, symmetric_incidence)",
        "role_variation": "Applies symmetric co-incidence (I - I^T = 0), 4-direction grid balance, and 4-way empty/zero/undefined separation",
        "concrete_picture": "Five silent defaults distort formal specifications: asymmetric hub counts, implicit radix/domain assumptions, collapsing `0` with empty/undefined, flattening 2D grouping, and omitting section choices.",
    },
    "PRES-07-SIXTEEN-SEATS-AND-ARBITRARY-SUBSET-LATTICE": {
        "scene": "interaction_constitution:dependent_constants",
        "state_tuple": "16 [8,4,4] codewords (0000..1111) & arbitrary observation subsets J subseteq Omega (|K| = 16)",
        "role_coordinate": "O(PRES-07; x, J) = H(x; J) = intersect_{a in J} H(x; {a}) across all 2^|Omega| subsets J",
        "role_variation": "Monotone horizon contraction K = H(empty) supseteq H(J_1) supseteq H(J_1 union J_2) supseteq H(Omega)",
        "concrete_picture": "As you adjoin observations step by step (`J = empty -> {type} -> {type, pos} -> Omega`), the compatible candidate set `H(x; J)` shrinks monotonically by set intersection, mirrored across the 16 `[8,4,4]` parity seats `0000..1111`.",
    },
    "PRES-08-INSTANTIATION-WHO": {
        "scene": "interaction_constitution:admission_joint_parameters",
        "state_tuple": "Instance k in (k, a, b) (|K| = 4) & row 1 ('Who') of 10x10 Interrogative Self-Return Matrix",
        "role_coordinate": "O(WHO; k, a, b) = k (concrete witness occurrence instantiating (a, b))",
        "role_variation": "Self-return (Who, Who) separates distinct occurrences k1 != k2 sharing identical projected attributes",
        "concrete_picture": "Before asking *what* value a formula takes, `WHO` asks *which concrete state instance `k in K`* is being measured — preventing two distinct particles or database rows with equal `(a, b)` features from being silently merged.",
    },
    "PRES-09-DISTINCTION-WHAT": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "Invariant value O(x) in I_p (|K| = 117) & row 2 ('What') of 10x10 Interrogative Matrix",
        "role_coordinate": "O(WHAT; x) = q(x) in I_p (projected equivalence-class invariant vs omitted fiber ker(q; s))",
        "role_variation": "Nulls within-fiber aliases y in H(x; p) while excluding E(x; p) = |K| - |H(x; p)| distinct classes",
        "concrete_picture": "`WHAT` names the exact invariant preserved by observation `q(x)` (such as letter family `'A/a'` vs `'B/b'`) while explicitly declaring which intra-class distinctions (uppercase vs lowercase) were left in `ker(q; s)`.",
    },
    "PRES-10-PRESENCE-AND-ORDER-WHEN": {
        "scene": "interaction_constitution:join_projection_order",
        "state_tuple": "Stage order (u >> v vs v >> u) on join_projection_order (|K| = 5) & row 3 ('When') of 10x10 Matrix",
        "role_coordinate": "O(WHEN; u, v) = R_{u>>v} - R_{v>>u} (sequential non-commutativity & epoch activation)",
        "role_variation": "Join-before-project (5 states) != project-before-join (9 pairs); stage cocycle R_v*D_u + S_v*R_u",
        "concrete_picture": "`WHEN` tracks composition order rather than wall-clock seconds: filtering/projecting *before* joining yields `9` pairs whereas joining *before* projecting yields `5` valid states (`|N(R)| = 4` commutator gap).",
    },
    "PRES-11-PRESENTATION-AND-LOCUS-WHERE": {
        "scene": "magnetic:common_reference_return",
        "state_tuple": "(signal, reference, path) in {-2..2}^3 (|K| = 125) & row 4 ('Where') of 10x10 Matrix",
        "role_coordinate": "O(WHERE; sig, ref, path) = sig - ref - path (chart/datum locus & address coordinate)",
        "role_variation": "Common-mode plane (ref, path) spans up to |H(p)| = 19 loci sharing equal differential reading until pinned",
        "concrete_picture": "A voltmeter reading `signal - reference - path = 0` (`WHERE` datum) looks identical across `19` different `(signal, reference, path)` ground elevations on `{-2..2}^3` until the local ground and return-path drop are specified.",
    },
    "PRES-12-CAUSATION-AND-WARRANT-WHY": {
        "scene": "interaction_constitution:dependent_constants",
        "state_tuple": "(alpha, h, e, c) in dependent_constants (|K| = 16) & row 5 ('Why') of 10x10 Matrix",
        "role_coordinate": "O(WHY; law) = minimal_hypothesis_set(J) + proof_certificate(C * E = 0)",
        "role_variation": "Separates algebraic identity warrant (mu0*eps0 = 1/c^2 on all 16 states) from accidental finite coincidence",
        "concrete_picture": "`WHY` identifies the co-holding structural relation behind an equality: `mu0 * eps0 = 1/c^2` holds across all `16` parameter states not by numerical luck, but because `(2*alpha*h/e^2)` and `(e^2/(2*alpha*h))` are exact multiplicative inverses.",
    },
    "PRES-13-MEDIATION-AND-OPERATION-HOW": {
        "scene": "magnetic:nonlinear_feedforward_composes",
        "state_tuple": "('direct' vs 'split', start, step) in nonlinear_feedforward_composes (|K| = 30) & row 6 ('How')",
        "role_coordinate": "O(HOW; route) = intermediate_trace(start -> start+step -> start+2*step) refining endpoint Delta",
        "role_variation": "Endpoint increment (d_lambda, d_E) merges 'direct' and 'split' routes (U = 1); midpoint trace resolves U -> 0",
        "concrete_picture": "Two routes from `i` to `i + 2*step` — one direct jump vs two half-steps — produce the exact same net `(Delta lambda, Delta E)` (`U = 1`), so `HOW` logs the intermediate midpoint trace that distinguishes the two mechanisms.",
    },
    "PRES-14-OPTION-AND-ORIENTATION-WHICH-WAY": {
        "scene": "interaction_constitution:regular_lift_counterexample",
        "state_tuple": "t in {-4..4} under exp(-1/t^2) (|K| = 9) & row 7 ('Which way') of 10x10 Matrix",
        "role_coordinate": "O(WHICH_WAY; t) = sgn(t) in {-1, 0, +1} (branch orientation & section choice s : I_p -> K)",
        "role_variation": "Breaks Z/2 orientation symmetry (-t <-> +t, T_h <-> T_c, floor vs ceiling) annihilated by even observables",
        "concrete_picture": "Whenever an observable squares away direction (`t^2` in `exp(-1/t^2)` or `(T_h - T_c)^2` in heat flow), `WHICH WAY` records the oriented branch sign `sgn(t)` or section convention (floor vs ceiling) chosen to lift back to `K`.",
    },
    "PRES-15-RELATION-AND-COINCIDENCE-WITH-AND": {
        "scene": "interaction_constitution:admission_joint_parameters",
        "state_tuple": "(k, a, b) in admission_joint_parameters (|K| = 4, |N(R)| = 0) & row 8 ('With / And') of 10x10 Matrix",
        "role_coordinate": "O(WITH_AND; x) = H_1(x) intersect H_2(x) on shared instance k",
        "role_variation": "Common-source fiber intersection shrinks U -> 0 cleanly when |N(R)| = 0 or flags |N(R)| > 0 coupling",
        "concrete_picture": "`WITH / AND` requires two properties to hold on the **same** state `k` (`H_1 intersect H_2`): on `admission_joint_parameters` (`|N(R)| = 0`), combining `a = 1` WITH `b = 0` narrows `{2, 3} intersect {0, 3}` to `{3}`.",
    },
    "PRES-16-EXCLUSION-AND-ALIASING-NOT-NT": {
        "scene": "interaction_constitution:empty_source_not_zero",
        "state_tuple": "(U(x; J), E(x; J)) on empty_source_not_zero (|K| = 5) & row 9 ('Not / Unresolved') of 10x10 Matrix",
        "role_coordinate": "O(NOT_ALIAS; x, J) = (U(x; J) = |H(J) \\ H(Omega)|, E(x; J) = |K \\ H(J)|)",
        "role_variation": "Conservation law U(x; J) + E(x; J) = M(x) keeps look-alike aliases U strictly separate from ruled-out E",
        "concrete_picture": "Not knowing whether candidate `y` is `x` (`y in H(x; J) \\ H(Omega; x)`, unresolved alias `U`) is distinct from proving `y != x` (`y in K \\ H(x; J)`, excluded state `E`), while their sum `U + E = M(x)` remains invariant.",
    },
    "PRES-17-ALTERNATIVE-AND-CLOSURE-WHETHER-OR": {
        "scene": "interaction_constitution:action_coefficient_return",
        "state_tuple": "(m, k, q, u) in action_coefficient_return (|K| = 54) & row 10 ('Whether / Or') of 10x10 Matrix",
        "role_coordinate": "O(WHETHER_OR; m, k, q, u) = ('unique', (u-kq)/m) | ('all-real',) | ('empty',)",
        "role_variation": "Exhaustive 3-branch partition of K into regular (m != 0), singular consistent (0 = 0), and inconsistent (0 != c)",
        "concrete_picture": "For linear law `m*x + k*q = u` across `54` parameter tuples, `WHETHER / OR` refuses to assume `m != 0`: it partitions the entire domain into regular unique solutions, singular consistent lines (`m=0, u=k*q`), and empty fibers (`m=0, u!=k*q`).",
    },
    "PRES-18-CONTINUATION-AND-SCOPE-PLUS4-PRCT": {
        "scene": "interaction_constitution:quantum_channel_admission",
        "state_tuple": "(s, r) in quantum_channel_admission (|K| = 21) & PRCT (S, D, R) + K -> K' scope guard",
        "role_coordinate": "O(PLUS4_PRCT; x) = (PRCT_signatures Sigma(x; y), cocycle R_{u>>v}, scope_witness K -> K')",
        "role_variation": "Tracks 4-cell signature partition (|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|) & finite-to-continuum extension hypotheses",
        "concrete_picture": "Beyond the 10 interrogative axes, `PRES-18` binds the 4-cell PRCT disagreement-signature partition and explicit `K -> K'` scope guard so theorems verified on finite carriers carry exact hypotheses when lifted to unbounded domains.",
    },
    "PRES-19-FRAME-PRESENTATIONS-R-BLOCKING-ZERO": {
        "scene": "interaction_constitution:thermochemical_sign",
        "state_tuple": "Constraint chain J_0 subset J_1 subset ... subset Omega on thermochemical_sign (|K| = 244)",
        "role_coordinate": "O(PRES-19; x, J_r) = U(x; J_r) = |intersect_{i<=r} H_i(x)| - |H(Omega; x)| -> 0",
        "role_variation": "Each independent frame presentation blocks a complementary alias subspace until U = 0 (leaving gauge H(Omega))",
        "concrete_picture": "On a 244-state thermochemical space, a single scalar dissipation reading leaves up to `U = 22` aliases; intersecting orthogonal frame constraints step by step drives observational aliasing monotonically to `U = 0`, isolating the exact physical symmetry fiber.",
    },

    # --- 8. TWENTY-TWO CONCEPT & CONSTRUCT DOSSIERS (CONCEPT-*) ---
    "CONCEPT-SCENE": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "(K, Omega, {q_a}_{a in Omega}, H(x; J)) anchored on alphabet_encoding_return (|K| = 117) across all 33 scenes",
        "role_coordinate": "O(SCENE; x, J) = (|H(Omega)|, U_1, U_2, E_12) partitioning K into 4 agreement/disagreement cells with U/M + E/M = 1",
        "role_variation": "5 Null-Place Scene Archetypes (E=0, |N(R)|=0, uniform bundle, rank-drop seam U in [0, 1] on |K|=117, gauge nullspace |H(Omega)|>1)",
        "concrete_picture": "Of the 117 occurrences, S and s share a case family. Relative to S, one occurrence agrees throughout, one differs only in the detailed description, none differs only in family and 115 differ in both. The empty class follows from the shared inscription. It is separate from an unrecorded observation and from the comma in the register calculation.",
    },
    "CONCEPT-INDEX": {
        "scene": "interaction_constitution:admission_joint_parameters",
        "state_tuple": "(k, a, b) in admission_joint_parameters (|K| = 4, |N(R)| = 0) & least-base sequence a(n)",
        "role_coordinate": "O(INDEX; k, a, b) = k (provenance key) vs (a, b) (value tuple); a(n) = 2, 3, 10, 6, 15, 91, ...",
        "role_variation": "Separates ordinal address k from stored payload O(k) and maps prime(n) -> least full-reptend base a(n)",
        "concrete_picture": "An array index `k` is the mailbox number, not the letter inside: two distinct mailboxes `k = 2` and `k = 3` can share channel `a = 1`, and across prime moduli `p_n`, the index sequence `a(n)` pins the smallest base `b` whose `1/p_n` reptend achieves full length `p_n - 1`.",
    },
    "CONCEPT-EQUIPOISE": {
        "scene": "interaction_constitution:passive_storage_balance",
        "state_tuple": "(q, p) in passive_storage_balance (|K| = 25), scale-symmetric Delta = floor(mu*x_0/W) - floor(C/W), & 5-tuple J(S,U,A,c,z)",
        "role_coordinate": "O(EQUIPOISE) = (D(x; J) = 0, Delta = floor(mu*x_0/W) - floor(C/W) = floor(mu*x_L/M) - floor(C/M), J(S,U,A,c,z))",
        "role_variation": "Delta + Delta_bar = mu (Delta_bar > 0 for mu > 0), 3*Delta_r = 3*Delta_s - (u_s+1) + xi*mu_r, & 999999 carry inverse",
        "concrete_picture": "Equipoise unites zero-sum shells in `passive_storage_balance` (`|K| = 25`), scale-symmetric lever counts `Delta = floor(mu*x_0/W) - floor(C/W) = floor(mu*x_L/M) - floor(C/M)` sharing mass `Delta + Delta_bar = mu`, dual bends `(P, P_bar)`, `(a+2)*k^2 > 2*x_0`, calibrated `H`-field convolutions `bits(u)_k ^ r_k ^ delta_k = 0`, and the lifted 5-tuple nines-complement involution `J(S, U, A, c, z)` (`999,999` carry coboundary inverse) & Markov flux split.",
    },
    "CONCEPT-PRCT": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "(S, D, R = D - S), 4-cell Sigma(x; y), & Schreier zipper kappa_r(s, t) = ell_r(s) ^ ell_r(t) ^ ell_r(s ^ t)",
        "role_coordinate": "O(PRCT; u >> v) = (S_v*S_u, D_v*D_u, R_v*D_u + S_v*R_u, kappa_r(S_{i-1}, s_i) in ker H_r)",
        "role_variation": "xor_gap = 1 when F_{0} or F_{0,1} = empty; 4680/4680 zipper triples, 192 = 16x12 basin weight, & (7,93,120) 24-state spheres",
        "concrete_picture": "Across composed stages `u >> v`, residuals obey `R_{u>>v} = R_v D_u + S_v R_u`; across multi-hop `[2^r-1, 2^r-1-r, 3]` Hamming walks, accumulating running syndrome `S_{i-1}` **first** zips nonlinear coset leaders via `kappa_r(S_{i-1}, s_i)` (`4,680 / 4,680` associator triples, `192 = 16 x 12` syndrome weight, `{0,3,5,6}` vs `{1,2,4,7}` parity membrane, and `(7, 93, 120)` packing `24` disjoint states).",
    },
    "CONCEPT-GF": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "GF(2^3) = F_2[x]/(x^3 + x + 1) on 7-bit glyph codes in alphabet_encoding_return (|K| = 117) & A(z) = sum_{n>=0} a_n z^n",
        "role_coordinate": "O(GF; a) = (GF(2^3) trace polynomial Tr(a*x), rational generating function (1 - z^m)*G(z) = P_{m,b}(z)/(1 - z))",
        "role_variation": "Frobenius squaring x -> x^2 cycles roots {alpha, alpha^2, alpha^4} of x^3 + x + 1 = 0, indexing [7,4,3] syndromes on |K| = 117",
        "concrete_picture": "On the 7-bit character codes of `alphabet_encoding_return` (`|K| = 117`), Galois field `GF(2^3) = F_2[x]/(x^3 + x + 1)` indexes `[7,4,3]` Hamming syndromes without integer multiplication, while rational generating functions `(1 - z^m)G(z)` fold periodic carry tables into finite polynomials.",
    },
    "CONCEPT-PI": {
        "scene": "interaction_constitution:dependent_constants",
        "state_tuple": "(alpha, h, e, c) in dependent_constants (|K| = 16), coupled law 2*pi^5*k^4 = 15*sigma*h^3*c^2, & Pi_prod",
        "role_coordinate": "O(PI) = (projection O(S; -), prime product Pi_prod, PrimeCount(x), Gamma(1/2)^2 = pi)",
        "role_variation": "Separates 4 overloaded pi roles while mu0*eps0 = 1/c^2 cancels 2*alpha*h/e^2 across 8-element fibers (U = 7) in dependent_constants",
        "concrete_picture": "Across `dependent_constants` (`|K| = 16`) and coupled constant law `15*sigma*h^3*c^2 = 2*pi^5*k^4`, `pi` separates into four distinct objects: coordinate projection `O(S; -)`, collision-free prime product `Pi_prod`, prime count, and Euler's continuum product `Gamma(1/2)^2 = pi`.",
    },
    "CONCEPT-EXP-ZETA-MU": {
        "scene": "interaction_constitution:regular_lift_counterexample",
        "state_tuple": "t in {-4..4} under exp(-1/t^2) in regular_lift_counterexample (|K| = 9) & divisor poset (N_+, |) (zeta * mu = id)",
        "role_coordinate": "O(EXP_ZETA_MU; t, f) = (exp(-1/t^2), sum_{d|n} f(d), sum_{d|n} mu(n/d)*g(d))",
        "role_variation": "At t = 0 all Taylor derivatives of exp(-1/t^2) vanish ('all-real' lift); on (N_+, |), mu(n/d) inverts zeta by nulling p^2 | (n/d)",
        "concrete_picture": "In `regular_lift_counterexample` (`|K| = 9`), `exp(-1/t^2)` has identically zero Taylor jet at `t = 0` and merges `+-t` off-origin (`U = 1`), while on finite divisibility posets `(N_+, |)`, `zeta` cumulates divisors and Möbius `mu` inverts `zeta` with zero series truncation.",
    },
    "CONCEPT-LOG": {
        "scene": "interaction_constitution:thermochemical_sign",
        "state_tuple": "('chemical', fwd, bwd) in {1..14}^2 (|K| = 244), log_2(3) convergents, & 7-axis SI lattice (s, m, kg, A, K, mol, cd)",
        "role_coordinate": "O(LOG) = (ln(fwd / bwd), log_2(3) convergents, integer SI kernel 15*sigma_SB*e^4*m_e*c = 16*pi^5*k_B^4*eps_0^2*R_inf)",
        "role_variation": "ln(a*b) = ln(a) + ln(b) linearizes 2^L / 3^k and eliminates h^(-3) across sigma_SB and R_inf in Z^7",
        "concrete_picture": "Logarithms linearize multiplicative ratios: `(fwd - bwd)*ln(fwd/bwd) >= 0` certifies chemical dissipation, continued-fraction convergents of `log_2(3)` characterize closest approaches of `2^L` to `3^k`, and projecting onto the 7-axis SI exponent lattice `Z^7` **first** isolates the exact Planck-eliminating identity `15*sigma_SB*e^4*m_e*c = 16*pi^5*k_B^4*eps_0^2*R_inf`.",
    },
    "CONCEPT-FOURIER-WALSH-TRIG": {
        "scene": "magnetic:grounded_harmonic_offset",
        "state_tuple": "(g, chi, v0, v1) in grounded_harmonic_offset (|K| = 108), Hadamard H_m on F_2^l, & DFT characters zeta_m^(j*k)",
        "role_coordinate": "O(WALSH_FOURIER; y, f) = (samples y_n = g + v_n with v_{n+1}+v_{n-1}=2*chi*v_n, sum_x (-1)^popcount(w&x) f(x))",
        "role_variation": "First differences y_{n+1} - y_n annihilate DC ground g to isolate harmonic ratio chi; Hadamard diagonalizes XOR on F_2^l",
        "concrete_picture": "In `grounded_harmonic_offset` (`|K| = 108`), harmonic samples `y_n = g + v_n` (`v_{n+1} + v_{n-1} = 2*chi*v_n`) mix DC ground `g` with cosine parameter `chi` until paired recovery separates `(g, chi)`, while Walsh signs `(-1)^popcount(w & x)` diagonalize XOR shifts without complex arithmetic.",
    },
    "CONCEPT-LINEAR-ARITHMETIC": {
        "scene": "interaction_constitution:linear_elimination",
        "state_tuple": "(z1, z2) in {-2..2}^2 (|K| = 25), Bockstein torsion (M*v)/p, & matrix H^T = Q*K = S*D*K",
        "role_coordinate": "O(LIN_ARITH; M, v) = (im_Z(M), Sat(im_Z(M)) / im_Z(M), Schur det(C)*det(A - B*C^(-1)*B^T))",
        "role_variation": "Fano star matrix det(L_fano) = 24 = 2^3 * 3 carries nontrivial integral Bockstein torsion at both p=2 and p=3",
        "concrete_picture": "Over the rationals `Q`, an invertible integer matrix `M` (`det = 24`) looks bijective, yet over the integers `Z` vectors `(M*v)/p` for `v in ker_{F_p}(M)` land strictly inside `Z^n \\ im_Z(M)` — exposing exact 2-torsion and 3-torsion invisible to floating-point linear algebra.",
    },
    "CONCEPT-MATHML": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "Presentation MathML (<msup>, <mfrac>, <mrow>) vs Content MathML (<apply><power/>...) on |K| = 117",
        "role_coordinate": "O(MATHML; tree) = (visual_layout_tree, content_operator_DAG) + ISO witness w1 = 1",
        "role_variation": "Presentation <msup><mi>x</mi><mn>2</mn></msup> merges power, contravariant index, and footnote (w1 = 1 -> 0)",
        "concrete_picture": "Presentation MathML `<msup><mi>T</mi><mn>2</mn></msup>` tells a browser *where* to draw `2` (`superscript`), leaving `U >= 1` semantic ambiguity between `T * T` and tensor component `T^2` until Content MathML `<apply><power/>...` or `<selector/>` pins the operator.",
    },
    "CONCEPT-ISO80000-TYPOGRAPHY": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "(glyph, inscription, codepoint) in alphabet_encoding_return (|K| = 117) & ISO 80000-2 posture rules",
        "role_coordinate": "O(ISO80000; token) = ('operator/constant/unit' if upright else 'variable/parameter', codepoint_branch)",
        "role_variation": "Separates upright d, e, pi, i from italic variables and keeps singleton variants (U+03D5 vs U+03C6, U = 0) distinct",
        "concrete_picture": "On the 117-glyph multiplex of `alphabet_encoding_return`, ISO 80000-2 treats typographic posture and variant codepoints as formal type bits: upright `d x` is the differential of `x` whereas italic `dx` is product `d * x`, and straight `U+03D5` never aliases `U+03C6`.",
    },
    "CONCEPT-X3D-SCENE": {
        "scene": "interaction_constitution:quantum_context_return",
        "state_tuple": "3D Bloch cross (x, y, z) in quantum_context_return (|K| = 7) & ISO/IEC 19775 X3D (DEF/USE, Viewpoint, SpotLight)",
        "role_coordinate": "O(X3D; node_path) = (viewport_projection, SpotLight_partition(|H(Omega)|, U, E)) with |H(Omega)| + U + E = |K|",
        "role_variation": "Single-axis projection collapses transverse coordinates (U = 4 at z = 0 on |K| = 7), resolved by orthogonal camera/coherence axes",
        "concrete_picture": "Projecting a 3D X3D scene onto a single 2D viewpoint collapses depth along camera rays and merges `DEF/USE` instances, just as `Z`-axis projection in `quantum_context_return` (`|K| = 7`) pools five `z = 0` states (`U = 4`) until transverse `(x/2, -y/2)` coordinates are read.",
    },
    "CONCEPT-STEP-BREP": {
        "scene": "magnetic:cycle_flux_return",
        "state_tuple": "edges (e1, e2, e3) in {-1, 0, 1}^3 in cycle_flux_return (|K| = 27) & ISO 10303-42 B-Rep / datum [A | B | C]",
        "role_coordinate": "O(STEP_BREP; solid) = (loop_sum e1 + e2 + e3, oriented_edges (e1, e2, e3), Euler V - E + F, datum [A | B | C])",
        "role_variation": "Zero net loop sum e1 + e2 + e3 = 0 pools 7 oriented edge triples (U = 6) in cycle_flux_return until individual co-edges are retained",
        "concrete_picture": "In `cycle_flux_return` (`|K| = 27`), a closed 3-edge boundary loop with net circulation `e1 + e2 + e3 = 0` hides `7` distinct oriented edge assignments (`U = 6`): ISO 10303 STEP B-Rep retains explicit oriented co-edges (`d_1 o d_2 = 0`) and non-commutative `[A | B | C]` datums lost by unindexed triangle soups.",
    },
    "CONCEPT-AT-REST-WARDING": {
        "scene": "magnetic:section_independent_calibration",
        "state_tuple": "(sign, exponent, mantissa_residual) & standing criterion lhs - rhs = 0 on calibration (|K| = 32)",
        "role_coordinate": "O(AT_REST; x) = (standing_annihilator C*E = 0, lossless_exponent_mantissa_split(raw16))",
        "role_variation": "Prevents floating-point catastrophic cancellation (x + eps) - x -> 0 by separating coarse scale from fine residual",
        "concrete_picture": "Adding `10^8 + 1` in low-precision float drops the `+1` significand into roundoff dust; splitting numbers into exact coarse exponent/quotient buckets plus an explicit integer residual keeps every standing conservation law `lhs - rhs = 0` exact.",
    },
    "CONCEPT-LIFECYCLE-AND-MUTUAL-NOT": {
        "scene": "interaction_constitution:join_projection_order",
        "state_tuple": "(k, a, b) in join_projection_order (|K| = 5, |N(R)| = 4), dyadic slice B(s) = s*2^(s-1), & covers W(r, n, k)",
        "role_coordinate": "O(LIFECYCLE; s, x) = (slice_profile Phi(m; u), B(s) = s*2^(s-1), K \\ ((K \\ H_a) union (K \\ H_b)))",
        "role_variation": "Complementary exclusions H_a, H_b in join_projection_order intersect to singletons {k} while excluding |N(R)| = 4 phantom pairs",
        "concrete_picture": "Across dyadic slices `s >= 1`, unit-span profiles evolve with slice sum `B(s) = s*2^(s - 1)`, while in `join_projection_order` (`|K| = 5`), complementary exclusions `(K \\ H_a)` and `(K \\ H_b)` cover `K \\ {x}` by De Morgan duality so `H_a intersect H_b = {x}`.",
    },
    "CONCEPT-SUBSTRATE-BLINDSPOT-AND-JARGON-CODEX": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "Observer inside projection q_obs on alphabet_encoding_return (|K| = 117), I - I^T = 0, & 81 standardized concepts",
        "role_coordinate": "O(BLINDSPOT; q_obs) = (ker(q_obs), p_k = N*z_k - S, symmetric_coincidence I(f, g) == I(g, f))",
        "role_variation": "Case-family projection q_obs on |K| = 117 cannot detect 0x20 case flips inside ker(q_obs) (U = 1) without orthogonal codepoint witness",
        "concrete_picture": "No projection `q_obs` can observe variations inside its own kernel `ker(q_obs)` (as case-family grouping on `alphabet_encoding_return`, `|K| = 117`, is blind to `0x20` uppercase/lowercase flips), while symmetric file co-incidence `I - I^T = 0` and explicit equation definitions (`J-01..J-81`) eliminate directional graph bias and opaque shorthand.",
    },
    "CONCEPT-H-RECONSTRUCTION-MIXED-DEFECT-AND-BOUNDARY": {
        "scene": "interaction_constitution:linear_elimination",
        "state_tuple": "(z1, z2) in linear_elimination (|K| = 25), H^T = Q*K = S*D*K, & Xi(u,v,w) = (q(u)-q(v)) - (q(u-v+w)-q(w))",
        "role_coordinate": "O(H_RECON; u, v) = (two_column_sum H_j(u) + H_j(v) in {0, 1, 2}, -sum_{j!=0} Xi(u, v, v+j) == r_u - r_v)",
        "role_variation": "Resolves sum-aliased pairs (z1 + z2 in linear_elimination, U <= 4) and recovers r_u - r_v purely from floor steps q(-) without mod",
        "concrete_picture": "Just as `z1 + z2` in `linear_elimination` (`|K| = 25`) merges internal pairs until the second coordinate is adjoined, dyadic section differences `H^T = Q*K = S*D*K` reconstruct `(u, v)`, `u & v`, and `u ^ v` without bitwise operators, and summing the 4-point floor stencil `Xi(u, v, v+j)` recovers `-(r_u - r_v)` without `mod`.",
    },
    "CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS": {
        "scene": "interaction_constitution:alphabet_encoding_return",
        "state_tuple": "16 [8,4,4] codewords (1 + 3 + 4 + 4 + 3 + 1 = 16) of operator null-capabilities (0x28 open-paren anchor U = 0)",
        "role_coordinate": "O(16_NOTS; seat) = (operator_null_capability, corresponding_2D_spatial_displacement)",
        "role_variation": "Open-paren anchor 0x28 has U = 0 in alphabet_encoding_return; 16 operator capability gaps partition into 5 spatial channels",
        "concrete_picture": "Treat mathematical notation itself as a mathematical object: each of the 16 `[8,4,4]` codewords catalogues a specific limit of flat 1D operator tokens (such as inline `+` or `/` lacking automatic span grouping), showing how that exact missing 1D capability corresponds to 2D fraction bars, scripts, and enclosures.",
    },
    "CONCEPT-DTT-TOPOS-GROUP-MODULE": {
        "scene": "magnetic:section_independent_calibration",
        "state_tuple": "(s0, s1, s2) in section_independent_calibration (|K| = 32), Sigma_{y in I_p} H(y), & [Gamma_m] in H^2(Z/mZ; Z)",
        "role_coordinate": "O(DTT_TOPOS; K, q) = (Sigma_{y in I_p} q^(-1)(y) ~= K, unit-span section Phi(u), [Gamma_m] in H^2(Z/mZ; Z))",
        "role_variation": "Changing section s -> s' shifts residuals by an exact coboundary (U = 1 across |K| = 32 in section_independent_calibration)",
        "concrete_picture": "In `section_independent_calibration` (`|K| = 32`), endpoint differences cancel intermediate section shifts uniformly (`U = 1` 2-sheet bundle), mirroring how dependent-type total space `Sigma_{y in I_p} q^(-1)(y) ~= K` and carry cocycle `Gamma_m(u, v) = floor((r_u + r_v)/m)` in `H^2(Z/mZ; Z)` glue fibers without arbitrary global coordinates.",
    },
    "CONCEPT-4096-COMPLETION": {
        "scene": "magnetic:section_independent_calibration",
        "state_tuple": "(s0, s1, s2) in calibration (|K| = 32), {0, 1}^12 lattice (|L| = 4096), & 256 x 16B = 4096B shared-page slots",
        "role_coordinate": "O(4096; role) = (mask_12bit, unique q_sec among 16^3 = 4096, bit-selective (slot & ~aft) | (src & aft) on 0x000..0xFF0)",
        "role_variation": "1 equivariant section among 4096, 2048+2048 Duquenne-Guigues split, & 0-bit equilibrium / 1-bit coset-leader page updates",
        "concrete_picture": "Enumerating all `16^3 = 4096` linear right-inverses `s : F_2^3 -> F_2^7` isolates `1` shift-equivariant section `q_sec` alongside the `2^12 = 4096` verification lattice, while across `256 x 16B = 4096B` shared-page slots (`0x000..0xFF0`), extracting `(un, aft) = (delta ^ ell(H(delta)), ell(H(delta)))` **first** enables collision-free bit-selective updates `(slot & ~aft) | (src & aft)`.",
    },
    "CONCEPT-GENERAL-CONTINUATION": {
        "scene": "interaction_constitution:linear_elimination",
        "state_tuple": "(z1, z2) in linear_elimination (|K| = 25) & 12 parameter-free pillars over arbitrary (m, b), PG(r-1, q), EpochInverse streams, Dedekind-Kummer ideals, & Bose-Fermi QEC",
        "role_coordinate": "O(CONTINUATION) = (Schur_elimination, CF_convergents, Three_Rulers, Duhamel_cocycle, Bockstein, de_Boor_D_r, EpochInverse_844, Bose_Fermi_QEC, Dedekind_Kummer)",
        "role_variation": "Lifts finite specimens (7, 10), PG(2, 2), and |K| = 25 linear_elimination to arbitrary moduli, prime powers, number-field ideal splitting, [8,4,4] stream codecs, and infinite-Fock QEC",
        "concrete_picture": "Finite benchmarks such as `linear_elimination` (`|K| = 25`, isolating internal kernel fibers under port summation) instantiate 12 parameter-free theorem pillars holding across arbitrary coprime `(m, b)`, projective spaces `PG(r-1, q)`, centered discrete Dirichlet Green's unit-trace inverse & de Boor's division-free spline differences, `2^L` vs `3^k` semigroup gaps & Laws 9-11 zero-winding falsifiers, `1.000x` `[8,4,4]` `EpochInverse` stream carriers, Voyager dispersive-gravitational telemetry & rectangular Casorati BBP shrinkage, 7-axis SI `hbar`-elimination, infinite-Fock Bose-Fermi stabilizer syndrome equivalence, cographic fault repair, and Dedekind-Kummer prime-ideal splitting & Euler-mass peeling.",
    },
}


def build_bespoke_q3_for_role(
    role_id: str,
    low7: int,
    inv7: int,
    inv7_fmt: str,
    e_not: int,
) -> Tuple[str, str]:
    """Generate a role-specific Question 3 and Worked Answer 3 testing the role's own
    mathematical evaluation coordinate/variation law alongside its 7-bit mirror vs domain exclusion."""
    spec = ROLE_SPECIFICATIONS_139.get(role_id)
    pop_l = bin(low7).count("1")
    pop_i = bin(inv7).count("1")
    if spec is None:
        q = (
            f"3. **Bit-Complement & Domain Scaling**: What is the 7-bit bitwise complement `0x7F ^ 0x{low7:02X}`, "
            f"and how does a fixed-width bitwise flip differ from declared exclusion $K \\setminus H(x; a)$?"
        )
        a = (
            f"- **Answer 3**: `0x7F ^ 0x{low7:02X} = 0x{inv7:02X}` (`{inv7}` = `{inv7_fmt}`), conserving `{low7} + {inv7} = 127` "
            f"and bit weight `{pop_l} + {pop_i} = 7`. `0x7F ^ c` acts only inside $\\mathbb{{F}}_2^7$, whereas domain exclusion "
            f"$K \\setminus H(x; a)$ (`{e_not}` states here) scales dynamically with the carrier $K$."
        )
        return q, a

    coord = spec["role_coordinate"]
    var = spec["role_variation"]
    q = (
        f"3. **Coordinate Law & 7-Bit Mirror Guard (`{role_id}`)**: What observable $O(\\text{{role}}; x)$ and variation law "
        f"does `{role_id}` evaluate on `{spec['scene']}`, and how does its 7-bit mirror `0x7F ^ 0x{low7:02X}` differ from carrier exclusion?"
    )
    a = (
        f"- **Answer 3**: `{role_id}` evaluates `{coord}` with variation law `{var}`. Its 7-bit ASCII mirror is "
        f"`0x7F ^ 0x{low7:02X} = 0x{inv7:02X}` (`{inv7}` = `{inv7_fmt}`, `{low7} + {inv7} = 127`, bit weight `{pop_l} + {pop_i} = 7`), "
        f"acting inside the fixed 128-code register $\\mathbb{{F}}_2^7$, whereas carrier exclusion $K \\setminus H(x; a)$ (`E = {e_not}`) "
        f"depends strictly on the declared domain $K$."
    )
    return q, a


_SCENE_TYPICAL_BLINDSPOT: Dict[str, str] = {
    "interaction_constitution:alphabet_encoding_return": "folds case or compatibility glyphs together without recording the omitted case bit or codepoint branch",
    "interaction_constitution:admission_joint_parameters": "evaluates a single channel in isolation without tracking companion-channel constraints on joint outcomes",
    "interaction_constitution:linear_elimination": "retains only the scalar sum `z1 + z2`, omitting internal counter-balancing differences `z1 - z2`",
    "interaction_constitution:join_projection_order": "commutes projections past relational joins without accounting for non-commuting intermediate fiber loss",
    "interaction_constitution:empty_source_not_zero": "collapses empty solution sets `()`, undefined inputs, and numeric `0` into a single untyped `False` or null state",
    "interaction_constitution:finite_return": "merges distinct state occurrences whenever their primary projected values coincide",
    "interaction_constitution:holonomy_not_emission": "infers zero interior field and zero radiative flux from a vanishing closed-loop boundary integral",
    "interaction_constitution:port_dual_transport": "records scalar port power `e * f` alone without separating reciprocal impedance scaling `(e/s, s*f)`",
    "interaction_constitution:rlc_mechanical_return": "monitors quadratic stored energy alone, omitting current-sign orientation and dissipative drive terms",
    "interaction_constitution:power_preserving_interconnection": "reads zero net absorbed power while omitting lossless skew-symmetric state circulation",
    "interaction_constitution:quantum_context_return": "measures diagonal `z`-axis populations alone, omitting transverse `(x, y)` phase coherence",
    "interaction_constitution:quantum_channel_admission": "inspects post-channel damped outputs without retaining pre-channel preparation parameters",
    "interaction_constitution:quantum_gram_bound": "records individual vector norms without retaining inner-product phase angles or Gram area",
    "interaction_constitution:ancilla_counterexample": "evaluates a subsystem from its reduced marginal density alone, omitting bipartite entanglement",
    "interaction_constitution:regular_lift_counterexample": "extrapolates from local smooth derivatives across a flat singular locus where rank drops",
    "interaction_constitution:thermochemical_sign": "records unsigned dissipation magnitude without retaining the sign of heat flow or reaction affinity",
    "interaction_constitution:action_coefficient_return": "divides by coefficient `m` without separating the singular rank-drop locus `m = 0`",
    "interaction_constitution:atomic_dependencies": "applies an infinite-nuclear-mass spectral ratio without retaining finite reduced-mass recoil",
    "interaction_constitution:cosmological_units": "fixes one composite density ratio while treating individual unit scales `(H, hbar, c, G)` as uniquely determined",
    "interaction_constitution:dependent_constants": "fixes wave speed `c` alone without resolving how `(alpha, h, e)` partition vacuum impedance",
    "interaction_constitution:passive_storage_balance": "groups states by equal energy shells `q^2 + p^2`, omitting phase-space angle and damping rate",
    "interaction_constitution:energy_coercive_bound": "applies a scalar energy bound without separating elastic deformation from external work",
    "interaction_constitution:maxwell_flux_bound": "records isotropic energy density `E^2 + B^2` without retaining directional Poynting flux `E x B`",
    "magnetic:section_independent_calibration": "reads net endpoint difference `s(2) - s(0)` without recording intermediate section shifts or reference datum `s(0)`",
    "magnetic:common_reference_return": "treats a differential reading as an absolute potential without pinning ground reference and return-path drop",
    "magnetic:cycle_flux_return": "retains closed-loop magnetic flux alone, omitting local edge-potential gauge coordinates",
    "magnetic:electromagnetic_gauge_transport": "identifies gauge-equivalent loop readings as a single state without fixing an explicit potential section",
    "magnetic:grounded_harmonic_offset": "eliminates baseline offset via first differences without recovering the DC ground datum",
    "magnetic:magnetic_absolute_scale_return": "infers capacitance from `i = C * dv` without guarding the zero-slope locus `dv = 0` where scale `C` is unpinned",
    "magnetic:mutual_energy_cross_terms": "evaluates symmetric coupled-coil energy without separating individual coil flux linkages",
    "magnetic:nonlinear_energy_coenergy": "equates stored energy with coenergy (`0.5 * L * i^2`), omitting the nonlinear Legendre split `W(lambda) != W*(i)`",
    "magnetic:nonlinear_feedforward_composes": "records two-step endpoint increments alone, omitting intermediate stage basepoints",
    "magnetic:sensor_law_not_storage_law": "integrates local differential sensor slopes without pinning the additive storage constant",
}

_NUMERAL_DISPLAY_LABELS: Dict[str, str] = {
    "DIGIT-0": "numeral `0`",
    "DIGIT-1": "numeral `1`",
    "DIGIT-2": "numeral `2`",
    "DIGIT-3": "numeral `3`",
    "DIGIT-4": "numeral `4`",
    "DIGIT-5": "numeral `5`",
    "DIGIT-6": "numeral `6`",
    "DIGIT-7": "numeral `7`",
    "DIGIT-8": "numeral `8`",
    "DIGIT-9": "numeral `9`",
    "NUM-HEX-BRIDGE": "hexadecimal numerals `0..F` and slot-16 sentinel `'G'`",
    "NUM-REPTEND-RADIX": "cyclic reptend numerals `142857` (`floor(bx/m)`)",
}

_OP_DISPLAY_LABELS: Dict[str, str] = {
    "OP-PAREN": "parentheses `()`",
    "OP-MINUS": "subtraction `-`",
    "OP-PLUS": "addition `+`",
    "OP-STAR": "multiplication `*`",
    "OP-SLASH": "division `/` and `//`",
    "OP-AMPERSAND": "bitwise AND `&`",
    "OP-CARET": "bitwise XOR `^`",
    "OP-PERCENT": "modulo `%`",
    "OP-BANG": "complement `!`",
    "OP-QUESTION": "query `?`",
    "OP-COMMA": "tuple comma `,`",
    "OP-COLON": "slice/type colon `:`",
    "OP-NORM-SCENE": "normalized completion `//s`",
    "OP-LT": "strict comparator `<`",
    "OP-GT": "strict comparator `>`",
    "OP-PIPE": "vertical bar `|`",
    "OP-EQUAL": "equality `=`",
    "OP-DOT": "radix/inner dot `.`",
    "OP-SEMICOLON": "stratum semicolon `;`",
    "OP-UNDERSCORE-SCRIPT": "subscript/blank `_`",
}

_SCENE_SPLIT_EXACT_RESOLUTION: Dict[str, str] = {
    "interaction_constitution:action_coefficient_return": "Partitions `m*x + k*q = u` into `(u - k*q)/m`, `'all-real'`, and `'empty'`",
    "interaction_constitution:admission_joint_parameters": "Intersects channel fibers `H_a(x) cap H_b(x)` across independent `(a, b)` (`U -> 0`)",
    "interaction_constitution:alphabet_encoding_return": "Adjoins discrete codepoint and case-posture metadata to glyph family (`U -> 0`)",
    "interaction_constitution:ancilla_counterexample": "Tests partial transpose `rho^(T_B)` to separate Bell entanglement from `Tr_B(rho)` (`U -> 0`)",
    "interaction_constitution:atomic_dependencies": "Adjoins reduced-mass recoil `(M*c*R/(m+M), m*M/(m+M))` to `2*c*R` (`U -> 0`)",
    "interaction_constitution:cosmological_units": "Pins `(H, hbar, c, omega)` alongside vacuum density ratio to determine `G`",
    "interaction_constitution:dependent_constants": "Resolves `1/c^2 = mu0*eps0` impedance fibers via `(alpha, mu0, eps0)` (`U -> 0`)",
    "interaction_constitution:empty_source_not_zero": "Separates empty `()`, `undefined`, `outside-domain`, and `(0,)` by typed status (`U -> 0`)",
    "interaction_constitution:energy_coercive_bound": "Separates internal energy `gamma*q^2/2 + E_extra` and `q^2` from external work `W`",
    "interaction_constitution:finite_return": "Intersects primary yield `a` with staggered return `b` (`U -> 0`)",
    "interaction_constitution:holonomy_not_emission": "Adjoins interior `(E x B, |E|^2 + |B|^2)` beyond vanishing loop circulation",
    "interaction_constitution:join_projection_order": "Evaluates `R_1 join R_2` on shared `k` before projection (`|N(R)| = 4` excluded)",
    "interaction_constitution:linear_elimination": "Couples sum `z1+z2` with antisymmetric difference `z1-z2` (`U -> 0`)",
    "interaction_constitution:maxwell_flux_bound": "Couples field energy `|E|^2 + |B|^2` with directional Poynting flux `E x B`",
    "interaction_constitution:passive_storage_balance": "Pairs energy shells `(q^2+p^2)/2` with damped velocity `(p, -q-p)` (`U -> 0`)",
    "interaction_constitution:port_dual_transport": "Splits port power `e * f` into dual `(e/s, s*f)` (`U -> 0`)",
    "interaction_constitution:power_preserving_interconnection": "Pairs conserved norm `|y|^2` with skew-symmetric velocity `(-k*y_2, k*y_1)` (`U -> 0`)",
    "interaction_constitution:quantum_channel_admission": "Retains pre-channel Bloch state `r` across `s = 0` damping (`U -> 0`)",
    "interaction_constitution:quantum_context_return": "Pairs diagonal `z`-populations with transverse `(x/2, -y/2)` coherence (`U -> 0`)",
    "interaction_constitution:quantum_gram_bound": "Pairs vector norms `(|u|^2, |v|^2)` with complex overlap `<u, v>` (`U -> 0`)",
    "interaction_constitution:regular_lift_counterexample": "Adjoins `sgn(t)` off-origin and flags the `t=0` `'all-real'` seam (`U -> 0`)",
    "interaction_constitution:rlc_mechanical_return": "Supplements RLC storage `(C*v^2+L*i^2)/2` with signed rates `(i/C, di/dt, i)` (`U -> 0`)",
    "interaction_constitution:thermochemical_sign": "Adjoins directional `sgn(T_h - T_c)` and `fwd - bwd` to scalar entropy rate",
    "magnetic:common_reference_return": "Pins `(signal, reference)` datum alongside `signal - reference - path`",
    "magnetic:cycle_flux_return": "Retains oriented edges `(e_1, e_2, e_3)` alongside loop sum `e_1+e_2+e_3`",
    "magnetic:electromagnetic_gauge_transport": "Fixes node-potential section `p - d` alongside gauge-invariant edge voltages (`U -> 0`)",
    "magnetic:grounded_harmonic_offset": "Recovers DC ground `g` alongside harmonic ratio `chi` from `y_n`",
    "magnetic:magnetic_absolute_scale_return": "Records static `(C, L, r)` calibration across the `dv=0` valley (`U -> 0`)",
    "magnetic:mutual_energy_cross_terms": "Pairs coupled coil energy with flux vector `(lambda_1, lambda_2)=L*i` (`U -> 0`)",
    "magnetic:nonlinear_energy_coenergy": "Separates nonlinear `(lambda, W, W*)` under Legendre duality `W + W* = i*lambda`",
    "magnetic:nonlinear_feedforward_composes": "Logs intermediate stage increments alongside net endpoint `(d_lambda, d_E)` (`U -> 0`)",
    "magnetic:section_independent_calibration": "Records leg increments `(s_1-s_0, s_2-s_1)` alongside net `s_2-s_0`",
    "magnetic:sensor_law_not_storage_law": "Pins additive storage datum `c_0` alongside differential sensor flux `lambda(i)` (`U -> 0`)",
}

_SCENE_COORD_MARKERS: Dict[str, Tuple[str, ...]] = {
    "interaction_constitution:action_coefficient_return": ("0/0", "all-real", "zero-denominator"),
    "interaction_constitution:admission_joint_parameters": ("H_a", "H_0", "N(R)", "joint domain", "marginal", "shared source", "occurrence identity", "tuple-key"),
    "interaction_constitution:alphabet_encoding_return": ("codepoint", "case-folding", "case toggling", "U+03", "NFKC", "posture", "MathML", "out-of-radix", "not-a-hexadecimal"),
    "interaction_constitution:ancilla_counterexample": ("ancilla", "bipartite", "partial transpose"),
    "interaction_constitution:atomic_dependencies": ("recoil", "reduced-mass", "Rydberg"),
    "interaction_constitution:cosmological_units": ("hbar", "cosmological", "vacuum"),
    "interaction_constitution:dependent_constants": ("mu0", "eps0", "coupling ratios"),
    "interaction_constitution:empty_source_not_zero": ("empty solution", "out-of-domain", "missing records", "forbidden pairs"),
    "interaction_constitution:energy_coercive_bound": ("coercive", "stiffness"),
    "interaction_constitution:finite_return": ("R_{u>>v}", "R = D - S"),
    "interaction_constitution:holonomy_not_emission": ("closed-loop boundary circulation", "radiative flux"),
    "interaction_constitution:join_projection_order": ("B(R o p, E)", "across joins", "projections, or Schur"),
    "interaction_constitution:linear_elimination": ("z1 - z2", "counter-circulating", "Schur", "Bockstein"),
    "interaction_constitution:maxwell_flux_bound": ("E x B", "Poynting"),
    "interaction_constitution:passive_storage_balance": ("(p, -q - p)", "(p, -q-p)", "energy shells", "damped velocity"),
    "interaction_constitution:port_dual_transport": ("two-port", "e/s", "s*f"),
    "interaction_constitution:power_preserving_interconnection": ("skew-symmetric", "gyroscopic"),
    "interaction_constitution:quantum_channel_admission": ("Kraus", "amplitude-damping", "pre-channel"),
    "interaction_constitution:quantum_context_return": ("x/2, -y/2", "transverse phase", "Bloch"),
    "interaction_constitution:quantum_gram_bound": ("Cauchy–Schwarz", "Cauchy-Schwarz", "Gram-determinant", "Gram"),
    "interaction_constitution:regular_lift_counterexample": ("singular loci", "singular bifurcations", "exp(-1/t^2)"),
    "interaction_constitution:rlc_mechanical_return": ("signed current", "drive-dissipation", "damping ratios"),
    "interaction_constitution:thermochemical_sign": ("detailed-balance", "chemical reaction", "T_h", "fwd"),
    "magnetic:common_reference_return": ("ground reference", "return-path", "common-mode"),
    "magnetic:cycle_flux_return": ("co-edge", "d_1 o d_2", "cycle_flux"),
    "magnetic:electromagnetic_gauge_transport": ("gauge loops", "potential section"),
    "magnetic:grounded_harmonic_offset": ("DC ground", "harmonic"),
    "magnetic:magnetic_absolute_scale_return": ("dv = 0", "dv=0", "turnaround"),
    "magnetic:mutual_energy_cross_terms": ("mutual", "flux linkage"),
    "magnetic:nonlinear_energy_coenergy": ("coenergy", "Legendre"),
    "magnetic:nonlinear_feedforward_composes": ("Delta(F; p, d)", "displaced basepoints"),
    "magnetic:section_independent_calibration": ("s_k - s_0", "Eq(q(J))", "shift-gauge", "section equivariance"),
    "magnetic:sensor_law_not_storage_law": ("storage constant", "sensor"),
}


_OP_ISOLATED_BY_ROLE: Dict[str, str] = {
    "OP-PAREN": "Treats parentheses `()` as erasable punctuation rather than an explicit non-associative tree node or centering-before-product guard",
    "OP-MINUS": "Evaluates subtraction `a - b` without retaining ground basepoint `(a, b)`, borrow chain, or affine offset centering before multiplication",
    "OP-PLUS": "Evaluates sum `u + v` without separating `CROSS(Lp, Lg, Lc, Ln)` prefix-carry propagation or `wt(u ^ v)`-bit pair orientation",
    "OP-STAR": "Multiplies affine/scaled records before centering (`880 / 1,023` failures) and collapses `0 * f = 0` and `(e/s)*(s*f)` fibers",
    "OP-SLASH": "Evaluates `/` or `//` without retaining Euclidean remainder `x % m` or guarding the `m = 0` rank-drop locus",
    "OP-AMPERSAND": "Evaluates bitwise meet `u & v` while discarding symmetric difference `u ^ v` and `wt(u ^ v)`-bit pair orientation",
    "OP-CARET": "Evaluates `x ^ y` without tracking carry `2*(x & y)`, Schreier multi-hop zipper `kappa_r`, or exponentiation separation",
    "OP-PERCENT": "Retains residue `x % m` alone while discarding integer winding multiple `m * (x // m)` in `m*Z`",
    "OP-BANG": "Negates isolated predicates without declaring ambient carrier `K`, merging empty, undefined, and excluded states into `False`",
    "OP-QUESTION": "Evaluates a partial query subset without tracking the unqueried compatibility fiber `within` where `U > 0`",
    "OP-COMMA": "Re-pairs marginal projections `(q_a(x), q_b(y))` across separate occurrences without checking shared-source compatibility",
    "OP-COLON": "Strips namespace qualifier or prefix slice `nu[:m-h]` after reading suffix `nu[m-h:]` or local scene name",
    "OP-NORM-SCENE": "Divides raw alias counts by `|K|` instead of `M(x) = |K| - |H(Omega; x)|`, conflating gauge symmetry with observation blur",
    "OP-LT": "Collapses ordered pairs `(a, b)` to boolean `[a < b]`, discarding gap `b - a` and merging `a = b` with `a > b`",
    "OP-GT": "Evaluates `[a > b]` or right-shift `x >> k` while discarding positive excess `a - b` or low-order bits `x & (2^k - 1)`",
    "OP-PIPE": "Overloads vertical bar `|` across bitwise OR, divisibility `d | n`, norm `|x|`, and conditioning without separating their kernels",
    "OP-EQUAL": "Reads projected equality `q(J; x) = q(J; y)` as source identity `x = y`, ignoring off-diagonal kernel aliases",
    "OP-DOT": "Evaluates inner dot `u . v` without transverse wedge `u ^ v` (or strips radix-point position from decimal significands)",
    "OP-SEMICOLON": "Flattens basepoint-step strata `(L; N)` or sequential stage compositions `S_1 ; S_2` into unstratified tuples",
    "OP-UNDERSCORE-SCRIPT": "Conflates unfilled template slot `____` with numeric `0` and strips upright-vs.-italic subscript posture",
}


def _join_resolution_clause(prefix: str, world_text: str) -> str:
    w_strip = world_text.strip()
    if not w_strip:
        return f"{prefix}."
    first_tok = w_strip.split()[0]
    if first_tok.isalpha() and first_tok[0].isupper() and first_tok[1:].islower():
        w_joined = w_strip[0].lower() + w_strip[1:]
    else:
        w_joined = w_strip
    return f"{prefix}; {w_joined}"


def build_typical_vs_no_throwaway_contrast(
    role_id: str,
    world_2026_text: str,
    primary_scene_ref: str = "",
) -> Tuple[str, str, str]:
    """Return `(pillar_label, isolated_projection_text, split_exact_formulation_text)` tailored
    to `role_id` in understated mathematical and engineering prose."""
    spec = ROLE_SPECIFICATIONS_139.get(role_id, {})
    sref = primary_scene_ref or spec.get("scene", "")
    scene_blindspot = _SCENE_TYPICAL_BLINDSPOT.get(
        sref,
        "retains only the projected coordinate while omitting the complementary kernel fiber",
    )

    if role_id.startswith(("DIGIT-", "NUM-")) or role_id in (
        "FOUNDATIONAL-MOD",
        "FOUNDATIONAL-Q",
        "FOUNDATIONAL-OFFSET",
        "OP-PLUS",
        "OP-MINUS",
        "OP-STAR",
        "OP-SLASH",
        "OP-PERCENT",
        "OP-CARET",
        "OP-AMPERSAND",
        "OP-NORM-SCENE",
        "CONCEPT-EQUIPOISE",
        "CONCEPT-LOG",
        "CONCEPT-PI",
        "CONCEPT-GF",
        "CONCEPT-EXP-ZETA-MU",
        "CONCEPT-FOURIER-WALSH-TRIG",
        "CONCEPT-LINEAR-ARITHMETIC",
        "CONCEPT-GENERAL-CONTINUATION",
    ):
        pillar = "Arithmetic · Logic · Description"
    elif role_id.startswith(("PRES-", "LAT-", "GR-", "VAR-")) or role_id in (
        "FOUNDATIONAL-PRESENTATION",
        "FOUNDATIONAL-UNDERSCORE",
        "FOUNDATIONAL-VINCULUM",
        "FOUNDATIONAL-NOMINAL",
        "OP-PAREN",
        "OP-COMMA",
        "OP-COLON",
        "OP-DOT",
        "OP-SEMICOLON",
        "OP-UNDERSCORE-SCRIPT",
        "CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS",
        "CONCEPT-MATHML",
        "CONCEPT-ISO80000-TYPOGRAPHY",
        "CONCEPT-X3D-SCENE",
        "CONCEPT-STEP-BREP",
    ):
        pillar = "Description · Logic · Arithmetic"
    else:
        pillar = "Logic · Arithmetic · Description"

    if role_id.startswith("LAT-"):
        let = role_id.split("-")[1]
        typical = (
            f"Treats `{let.lower()} / {let}` as an unanchored variable label independent of its ASCII parity seat; "
            f"{scene_blindspot}."
        )
    elif role_id.startswith("GR-"):
        gname = role_id.split("-", 1)[1]
        typical = (
            f"Assigns Greek `{gname}` across domains without tracking its Unicode case-bit seam; "
            f"{scene_blindspot}."
        )
    elif role_id.startswith("VAR-"):
        vname = role_id.split("-", 1)[1]
        typical = (
            f"Folds caseless variant `{vname}` onto its lowercase Greek parent under TeX or Unicode `NFKC` normalization, "
            f"merging distinct operators within one expression."
        )
    elif role_id.startswith("DIGIT-"):
        num_lbl = _NUMERAL_DISPLAY_LABELS.get(role_id, f"numeral `{role_id.split('-', 1)[-1]}`")
        typical = (
            f"Treats {num_lbl} as an unindexed base-10 scalar literal independent of its binary carry/parity seat; "
            f"{scene_blindspot}."
        )
    elif role_id.startswith("NUM-"):
        num_lbl = _NUMERAL_DISPLAY_LABELS.get(role_id, "radix numeral representation")
        typical = (
            f"Treats {num_lbl} as an unindexed scalar representation independent of its modular carry seat; "
            f"{scene_blindspot}."
        )
    elif role_id.startswith("OP-"):
        op_clause = _OP_ISOLATED_BY_ROLE.get(
            role_id,
            f"Evaluates {_OP_DISPLAY_LABELS.get(role_id, 'operator token')} without retaining its complementary coordinate",
        )
        typical = f"{op_clause}; {scene_blindspot}."
    elif role_id.startswith("PRES-"):
        if role_id.startswith(("PRES-01", "PRES-02", "PRES-03", "PRES-04", "PRES-05")):
            pres_clause = "Flattens 2D mathematical layout into linear 1D text without recording the spatial displacement channel"
        elif role_id.startswith("PRES-06"):
            pres_clause = "Imposes asymmetric hub-citation arrows and mixes dynamic trajectory verbs into standing criteria"
        elif role_id.startswith("PRES-07"):
            pres_clause = "Collapses repeated codeword occurrences onto word types and evaluates a single fixed observation subset"
        elif role_id.startswith("PRES-19"):
            pres_clause = "Caps observation families at a fixed container width rather than intersecting arbitrary frame projections"
        else:
            pres_clause = "Evaluates a single diagnostic axis in isolation without its off-diagonal couplings and scope guard"
        typical = f"{pres_clause}; {scene_blindspot}."
    elif role_id == "CONCEPT-GENERAL-CONTINUATION":
        typical = (
            "Treats finite specimens `(7, 10)`, `[7,4,3]`, and `4096` as parameter-bound special cases "
            "rather than concrete instances of general continuum theorems."
        )
    else:
        typical = f"{scene_blindspot[0].upper()}{scene_blindspot[1:]}."

    nothrow_txt = world_2026_text
    if role_id.startswith(("LAT-", "GR-", "DIGIT-", "NUM-", "OP-", "FOUNDATIONAL-", "PRES-", "CONCEPT-")) and role_id != "CONCEPT-GENERAL-CONTINUATION":
        res_clause = _SCENE_SPLIT_EXACT_RESOLUTION.get(sref, "")
        markers = _SCENE_COORD_MARKERS.get(sref, ())
        if res_clause and not any(m in world_2026_text for m in markers):
            nothrow_txt = _join_resolution_clause(res_clause, world_2026_text)

    return pillar, typical, nothrow_txt


