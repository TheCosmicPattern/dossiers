#!/usr/bin/env python3
"""NORMS whole-system exchange closure: the eleven-layer verification engine.

Reads and executes the observed data and the exact relational modules in
planetary_normalization/ (READ-ONLY — zero mutation of any hash-pinned file)
across all 11 solar-system and cosmological exchange layers, verifying every
step of the whole-system exchange against an adversarial failing twin: for each
law, the exact amount by which the closure fails when the term under test is
dropped.

Zero-configuration modes (never crash with cryptic import tracebacks):
  python3 -B norms_whole_exchange_closure.py --standalone
      Pure Python 3.9+ standard library only (zero numpy/scipy, zero external
      datasets). Runs 10 self-contained exact algebraic & failing-twin checks
      spanning the core laws of Layers 1-11 in an empty directory.
  python3 -B norms_whole_exchange_closure.py --doctor
      Checks Python, numpy/scipy, resolved dataset root, SHA-256 manifest, and
      Layer 11 SPDF rebuild status, printing exact copy-paste fixes if needed.
  python3 -B norms_whole_exchange_closure.py --verify-manifest
      Verifies every required corpus file byte-for-byte against
      NORMS_DATASET_MANIFEST.json (SHA-256).
  python3 -B norms_whole_exchange_closure.py --export-bundle /path/to/bundle
      Packages ONLY the exact manifest-verified minimal corpus (~360 MB vs
      6.2 GB) into a portable, zero-config bundle and verifies every SHA-256.
  python3 -B norms_whole_exchange_closure.py [--norms-root PATH]
      Runs full 11-layer corpus verification (requires numpy, scipy, and either
      a portable NORMS bundle or the full planetary_normalization/ archive).
"""

from __future__ import annotations

import argparse
import cmath
from fractions import Fraction
import hashlib
import importlib
import json
import math
import os
from pathlib import Path
import shutil
import statistics
import sys
import time
from typing import Any, Callable

SHIPPING_ROOT = Path(__file__).resolve().parent
MANIFEST_FILENAME = "NORMS_DATASET_MANIFEST.json"
DEFAULT_NORMS_ROOT = Path.home() / "OEIS" / "research" / "planetary_normalization"
NORMS_ROOT = Path(os.environ.get("NORMS_ROOT", DEFAULT_NORMS_ROOT))
PEER_SCRATCH_OVERRIDE: Path | None = (
    Path(os.environ["NORMS_PEER_SCRATCH"]) if os.environ.get("NORMS_PEER_SCRATCH") else None
)

# Lazily populated only when full-corpus verification runs (so --standalone and
# --doctor work on plain Python 3.9+ without numpy, scipy, or local datasets).
np: Any = None
minimum_spanning_tree: Any = None
bosonic_gap_relation: Any = None
io_jupiter_event_relations: Any = None
layer_flow_relation: Any = None
particle_current_exchange: Any = None
read_cassini_mag: Any = None
read_ice_shell_regimes: Any = None
read_induction_archive: Any = None
read_titan_chemistry: Any = None

_CORPUS_MODULES: tuple[str, ...] = (
    "bosonic_gap_relation",
    "io_jupiter_event_relations",
    "layer_flow_relation",
    "particle_current_exchange",
    "read_cassini_mag",
    "read_ice_shell_regimes",
    "read_induction_archive",
    "read_titan_chemistry",
)

_HELIOSPHERE_REBUILD_FILES: tuple[str, ...] = (
    "sources/heliosphere_reduced/PROVENANCE.json",
    "sources/heliosphere_reduced/REDUCTION_SPEC.frozen.json",
    "sources/heliosphere_reduced/REPRODUCTION_REPORT.json",
    "sources/heliosphere_reduced/SCENE_AND_TRANSITIONS.json",
    "sources/heliosphere_reduced/many_directional_and_cores_results.rebuilt.json",
    "sources/heliosphere_reduced/LADDER_PROVENANCE.json",
    "sources/heliosphere_reduced/LADDER_SPEC.frozen.json",
    "sources/heliosphere_reduced/LADDER_REPRODUCTION_REPORT.json",
    "sources/heliosphere_reduced/whole_system_exchange_public_test_results.rebuilt.json",
)


def _display_path(path: Path) -> str:
    """Format a path cleanly using ~/ when under the user's home directory."""
    try:
        rel = path.resolve().relative_to(Path.home().resolve())
        return f"~/{rel.as_posix()}"
    except Exception:
        return str(path)


def _candidate_norms_roots(explicit: str | None = None) -> list[tuple[str, Path]]:
    """Ordered zero-config search locations for the NORMS dataset bundle/corpus."""
    out: list[tuple[str, Path]] = []
    seen: set[str] = set()

    def _add(label: str, p: Path) -> None:
        key = str(p.expanduser())
        if key not in seen:
            seen.add(key)
            out.append((label, p.expanduser()))

    if explicit:
        _add("--norms-root", Path(explicit))
        return out
    if os.environ.get("NORMS_ROOT"):
        _add("$NORMS_ROOT", Path(os.environ["NORMS_ROOT"]))
    cwd = Path.cwd()
    _add("./norms_bundle", cwd / "norms_bundle")
    _add("./planetary_normalization", cwd / "planetary_normalization")
    _add("<script>/norms_bundle", SHIPPING_ROOT / "norms_bundle")
    _add("<script>/planetary_normalization", SHIPPING_ROOT / "planetary_normalization")
    _add("<repo>/planetary_normalization", SHIPPING_ROOT.parent / "planetary_normalization")
    _add("default ~/OEIS/research/planetary_normalization", DEFAULT_NORMS_ROOT)
    return out


def _looks_like_norms_root(path: Path) -> bool:
    return path.is_dir() and (
        (path / "barycenter_results.json").is_file()
        or (path / MANIFEST_FILENAME).is_file()
    )


def _resolve_norms_root(explicit: str | None = None) -> tuple[Path | None, list[tuple[str, Path]]]:
    candidates = _candidate_norms_roots(explicit)
    for _, cand in candidates:
        if _looks_like_norms_root(cand):
            return cand.resolve(), candidates
    return None, candidates


def _resolve_peer_scratch(norms_root: Path, explicit: str | None = None) -> Path:
    if explicit:
        return Path(explicit).expanduser().resolve()
    if PEER_SCRATCH_OVERRIDE is not None:
        return PEER_SCRATCH_OVERRIDE.expanduser().resolve()
    return norms_root / "sources" / "heliosphere_reduced"


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        while True:
            chunk = fh.read(1 << 20)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def _load_manifest(
    manifest_path: Path | None = None, norms_root: Path | None = None
) -> tuple[Path | None, dict[str, Any] | None]:
    candidates = []
    if manifest_path is not None:
        candidates.append(manifest_path)
    candidates.append(SHIPPING_ROOT / MANIFEST_FILENAME)
    if norms_root is not None:
        candidates.append(norms_root / MANIFEST_FILENAME)
    candidates.append(NORMS_ROOT / MANIFEST_FILENAME)
    for cand in candidates:
        if cand.is_file():
            return cand, json.loads(cand.read_text(encoding="utf-8"))
    return None, None


def _require_scientific_deps() -> tuple[bool, list[str]]:
    """Lazily import numpy and scipy with actionable setup messages."""
    global np, minimum_spanning_tree
    missing: list[str] = []
    if np is None:
        try:
            np = importlib.import_module("numpy")
        except ImportError:
            missing.append("numpy")
    if minimum_spanning_tree is None:
        try:
            csgraph = importlib.import_module("scipy.sparse.csgraph")
            minimum_spanning_tree = csgraph.minimum_spanning_tree
        except ImportError:
            missing.append("scipy")
    if missing:
        return False, [
            f"Missing Python package(s): {', '.join(missing)}.",
            "Install them with:  python3 -m pip install numpy scipy",
            "Or run zero-dependency algebraic verification right now with:",
            "  python3 -B shipping_pack/norms_whole_exchange_closure.py --standalone",
        ]
    return True, []


def _load_norms_modules(norms_root: Path) -> tuple[bool, list[str]]:
    """Bind NORMS_ROOT and lazily import the read-only NORMS helper modules."""
    global NORMS_ROOT
    NORMS_ROOT = norms_root.resolve()
    root_str = str(NORMS_ROOT)
    if root_str in sys.path:
        sys.path.remove(root_str)
    sys.path.insert(0, root_str)

    # Clear cached corpus modules if NORMS_ROOT changed during the same process.
    for mod_name in (*_CORPUS_MODULES, "solar_propagation", "observer", "retained_order",
                     "situated_determination", "situated_sieve", "barycenters"):
        existing = sys.modules.get(mod_name)
        if existing is not None:
            mod_file = getattr(existing, "__file__", None)
            if mod_file and not Path(mod_file).resolve().is_relative_to(NORMS_ROOT):
                del sys.modules[mod_name]

    missing_mods: list[str] = []
    for mod_name in _CORPUS_MODULES:
        try:
            globals()[mod_name] = importlib.import_module(mod_name)
        except Exception as exc:
            missing_mods.append(f"{mod_name} ({exc})")
    if missing_mods:
        return False, [
            f"Could not import NORMS helper module(s) from {_display_path(NORMS_ROOT)}:",
            *[f"  - {m}" for m in missing_mods],
            "Run --doctor or --verify-manifest to inspect missing/corrupted corpus files.",
        ]
    return True, []


def _effective_masses_from_states(
    x: np.ndarray, velocity: np.ndarray, mu: np.ndarray, c: float = 299792.458
) -> tuple[np.ndarray, np.ndarray]:
    """Exact weak-field effective mass and normalized weight law from center_definition.py:25-60."""
    distances = np.linalg.norm(x[..., :, None, :] - x[..., None, :, :], axis=-1)
    diagonal = np.eye(len(mu), dtype=bool)
    distances = np.where(diagonal, np.inf, distances)
    kinetic = np.sum(velocity * velocity, axis=-1) / (2.0 * c * c)
    potential = -np.sum(mu / distances, axis=-1) / (2.0 * c * c)
    effective = mu * (1.0 + kinetic + potential)
    weights = effective / np.sum(effective, axis=-1, keepdims=True)
    return effective, weights


def verify_act_1_barycentric_receptive_zero_and_verted_torus() -> dict[str, Any]:
    """Act I: Whole-Formation Receptive-Zero, Three-Term Relativistic Weight Coupling,
    Two-Epoch Connection K(t_e, t_r), 15-Component Wedge Shear GH_{a,b}, and
    Phased-Observer Deconvolution (Apparent Inverted Torus -> True Verted Torus).
    """
    bary_json = json.loads((NORMS_ROOT / "barycenter_results.json").read_text())
    center_json = json.loads((NORMS_ROOT / "center_definition_results.json").read_text())
    persp_json = json.loads((NORMS_ROOT / "perspective_results.json").read_text())

    # 1. Exact 2047 non-empty mass-support subsets & 4,190,209 ordered group relations
    support_count = len(bary_json["support"])
    assert support_count == 11
    assert bary_json["all_nonempty_groups"] == 2**support_count - 1 == 2047
    assert bary_json["ordered_group_relations_including_self"] == (2**support_count - 1) ** 2 == 4190209

    # 2. Three-term relativistic missing-support weight coupling (center_definition.py:25-60)
    # The mass parameters are the recorded DE440 values. The positions and velocities below are
    # NOT ephemeris states: they are a representative 11-body configuration in km and km/s
    # (Sun + 8 planets + Moon + Pluto) built from round radii and evenly spaced angles. On any
    # configuration the three terms sum to the full centre, so this block tests the decomposition
    # and the size of the kept-body weight shift, not the 2026 ephemeris. The attained DE440
    # shift is read from center_definition_results.json further down.
    mu_all = np.array([row["GM_km3_s2"] for row in bary_json["support"]], dtype=float)
    r_au = np.array([0.005, 0.39, 0.72, 1.00, 1.0025, 1.52, 5.20, 9.58, 19.20, 30.05, 39.48])
    angles = np.linspace(0.1, 5.8, 11)
    AU_KM = 149597870.7
    pos_all = np.column_stack([
        r_au * AU_KM * np.cos(angles),
        r_au * AU_KM * np.sin(angles),
        0.03 * r_au * AU_KM * np.sin(2.0 * angles),
    ])
    v_mag = np.sqrt(mu_all[0] / np.maximum(r_au * AU_KM, 1.0e5))
    v_mag[0] = 0.013
    vel_all = np.column_stack([
        -v_mag * np.sin(angles),
        v_mag * np.cos(angles),
        0.02 * v_mag * np.cos(2.0 * angles),
    ])

    # Full 11-body effective weights vs 10-body (omitting Jupiter, index 6)
    keep = [i for i in range(11) if i != 6]
    _, w_full = _effective_masses_from_states(pos_all, vel_all, mu_all)
    _, w_part_sub = _effective_masses_from_states(pos_all[keep], vel_all[keep], mu_all[keep])

    # Full center = Part center + Weight-shift on kept bodies + External body contribution
    b_full = np.sum(w_full[:, None] * pos_all, axis=0)
    b_part = np.sum(w_part_sub[:, None] * pos_all[keep], axis=0)
    weight_shift_on_kept = np.sum((w_full[keep] - w_part_sub)[:, None] * pos_all[keep], axis=0)
    external_term = w_full[6] * pos_all[6]
    three_term_identity_error_km = float(
        np.linalg.norm(b_full - (b_part + weight_shift_on_kept + external_term))
    )
    kept_weight_shift_norm_km = float(np.linalg.norm(weight_shift_on_kept))
    assert three_term_identity_error_km < 1e-7
    assert kept_weight_shift_norm_km > 0.01  # Non-zero relativistic weight coupling!

    # Failing twin: dropping the kept-body relativistic weight shift leaves a non-zero defect
    failing_twin_two_term_error_km = float(
        np.linalg.norm(b_full - (b_part + external_term))
    )
    assert failing_twin_two_term_error_km > 0.01

    # Also verify the attained DE440 relativistic shift and normalized closure from center_definition_results.json
    w2026 = center_json["window_2026"]
    rel_shift_range_km = w2026["available_relativistic_shift_km"]
    max_norm_closure_km = float(center_json["max_normalized_closure_km"])
    assert rel_shift_range_km[1] > 2.0e-5
    assert max_norm_closure_km < 1.0e-9

    # 3. Two-Epoch Center Connection K(t_e, t_r) & Verted vs Inverted Torus Deconvolution
    # When an internal observer sits on a rotating/orbiting worldline (e.g. Earth center),
    # reception normalization sets B_norm(t) = 0 at every epoch, so the received vector is:
    #   Delta(t_e, t_r) = z(t_e) + K(t_e, t_r),   K(t_e, t_r) = B(t_e) - B(t_r).
    # From perspective_results.json:
    assert persp_json["normalization"]["center"] == "B_normalized(t) identically zero"
    obs_records = persp_json["observer_records"]
    earth_obs = obs_records["earth_center"]
    nested_obs = obs_records["inherited_nested_mass"]

    # Local Earth observer's annual orbital excursion around the whole-field center is 299.19 million km (~2 AU):
    earth_origin_excursion_max_km = float(earth_obs["removed_source_origin_excursion_km"][1])
    nested_origin_excursion_max_km = float(nested_obs["removed_source_origin_excursion_km"][1])
    assert earth_origin_excursion_max_km > 2.99e8
    assert nested_origin_excursion_max_km < 1.0

    # Because the local Earth observer is phased inside the prism, Jupiter's apparent radial distance
    # swings by 309,598,144.29 km ([633.05M, 942.65M] km), folding its trajectory into an apparent
    # epicyclic / inverted-torus loop, whereas the true barycentric radial span from inherited_nested_mass
    # is only 18,762,022.80 km ([779.05M, 797.82M] km) — a 16.50x apparent radial modulation!
    earth_jup_range = earth_obs["targets"]["jupiter_system"]["range_km"]
    nested_jup_range = nested_obs["targets"]["jupiter_system"]["range_km"]
    apparent_radial_modulation_span_km = float(earth_jup_range[1] - earth_jup_range[0])
    true_bary_radial_span_km = float(nested_jup_range[1] - nested_jup_range[0])
    apparent_to_true_modulation_ratio = apparent_radial_modulation_span_km / true_bary_radial_span_km
    assert apparent_radial_modulation_span_km > 3.09e8
    assert true_bary_radial_span_km < 1.88e7
    assert apparent_to_true_modulation_ratio > 16.4

    # Common-epoch edge closure across all 55 pairs:
    formation_evo = persp_json["contact_discrimination"]["evolution"]["formation"]
    max_common_epoch_edge_error_km = float(
        formation_evo["complete_common_epoch_edge_return"]["max_abs"]
    )
    omitted_epoch_edge_defect_max_km = float(
        formation_evo["complete_edge_error_without_epoch_displacement"]["max_abs"]
    )
    assert max_common_epoch_edge_error_km < 1.0e-5
    assert omitted_epoch_edge_defect_max_km > 199000.0  # 199,698.61 km edge failure when emission-to-common-epoch displacement is dropped!

    # 4. Whole-Formation 15-Component Alternating Wedge Tensor GH_{a,b} = G_a H_b - G_b H_a
    # (Scale-free anisotropic shear and torsional twist of the 11-body solar-system formation)
    assert (
        formation_evo["whole_tensor_reading"]
        == "G=sum ee^T; H=sum(e de^T+de e^T); K=sum de de^T; retain all G_a H_b-G_b H_a"
    )
    # Compute the 15 alternating wedge components GH_{a,b} = G_a H_b - G_b H_a directly from
    # the 11-body 55-edge formation state (pos_all, vel_all):
    edges_e = []
    edges_de = []
    for i in range(11):
        for j in range(i + 1, 11):
            edges_e.append(pos_all[i] - pos_all[j])
            edges_de.append(vel_all[i] - vel_all[j])
    E_mat = np.array(edges_e)
    dE_mat = np.array(edges_de)
    G_mat = E_mat.T @ E_mat
    H_mat = E_mat.T @ dE_mat + dE_mat.T @ E_mat
    sym_pairs = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]
    G_vec = [float(G_mat[p]) for p in sym_pairs]
    H_vec = [float(H_mat[p]) for p in sym_pairs]
    gh_wedges = []
    for a in range(6):
        for b in range(a + 1, 6):
            gh_wedges.append(abs(G_vec[a] * H_vec[b] - G_vec[b] * H_vec[a]))
    gh_nonzero_components = sum(1 for val in gh_wedges if val > 1.0e20)
    assert len(gh_wedges) == 15
    assert gh_nonzero_components == 15

    # Also verify emission_order_witness in perspective_results.json
    assert len(persp_json["emission_order_witness"]["epochs"]) == 3

    return {
        "act": "I_whole_formation_receptive_zero_and_verted_torus",
        "status": "VERIFIED",
        "nonempty_mass_support_subsets": 2047,
        "ordered_group_relations": 4190209,
        "three_term_relativistic_weight_coupling": {
            "three_term_identity_error_km": three_term_identity_error_km,
            "kept_body_relativistic_weight_shift_km": kept_weight_shift_norm_km,
            "failing_twin_dropped_weight_shift_error_km": failing_twin_two_term_error_km,
            "de440_2026_relativistic_shift_range_km": rel_shift_range_km,
            "de440_max_normalized_closure_km": max_norm_closure_km,
        },
        "two_epoch_connection_and_verted_torus_deconvolution": {
            "max_common_epoch_edge_error_km": max_common_epoch_edge_error_km,
            "omitted_epoch_edge_defect_max_km": omitted_epoch_edge_defect_max_km,
            "earth_observer_origin_excursion_max_km": earth_origin_excursion_max_km,
            "apparent_earth_vantage_jupiter_radial_swing_km": apparent_radial_modulation_span_km,
            "true_barycentric_jupiter_radial_span_km": true_bary_radial_span_km,
            "apparent_to_true_radial_modulation_ratio": round(apparent_to_true_modulation_ratio, 4),
        },
        "whole_formation_GH_wedge_shear": {
            "wedge_component_count": len(gh_wedges),
            "nonzero_anisotropic_shear_components": gh_nonzero_components,
            "max_GH_wedge_km3_s": max(gh_wedges),
            "whole_tensor_reading": formation_evo["whole_tensor_reading"],
        },
    }


def verify_act_2_sun_constellation_earth_circuit() -> dict[str, Any]:
    """Act II: Sun <-> Solar-System 4-Body Affine Orientation Flips <-> OMNI2 IMF Endpoint
    Bilinear Algebra <-> Earth Dipole-Tilt, Weimer 17-Term Ionosphere, and Ground/Seafloor Transfer.
    """
    sw_json = json.loads((NORMS_ROOT / "solar_weather_constellation_return_results.json").read_text())

    mag_scene = sw_json["magnetic_endpoint_scene"]
    assert sw_json["status"] == "PASS_SOLAR_WEATHER_FORMATION_INCIDENCE"
    assert mag_scene["declared_hour_count"] == 8760
    assert mag_scene["attained_direction_hour_count"] == 8711
    assert mag_scene["attained_adjacent_relation_count"] == 8696
    assert mag_scene["opposed_endpoint_relation_count"] == 3
    assert mag_scene["opposed_endpoint_left_indices"] == [682, 2061, 7923]

    # Verify Lagrange-Brahmagupta-Fibonacci exact rational bilinear identity at every attained
    # adjacent relation: (u . v)^2 + (u ^ v)^2 == (u . u)(v . v).
    # The four stored readings satisfy the identity among themselves whenever they were
    # derived together, so agreement of the stored values proves nothing about the endpoints.
    # Each reading is therefore recomputed from the two recorded endpoint vectors and compared.
    endpoint_relations = mag_scene["endpoint_relations"]
    assert len(endpoint_relations) == mag_scene["attained_adjacent_relation_count"]
    for rel in endpoint_relations:
        (ux, uy), (vx, vy) = (
            tuple(Fraction(c) for c in endpoint) for endpoint in rel["endpoint_incidence"]
        )
        readings = rel["derived_bilinear_readings"]
        pairing = ux * vx + uy * vy
        alt = ux * vy - uy * vx
        left_sq = ux * ux + uy * uy
        right_sq = vx * vx + vy * vy
        assert Fraction(readings["pairing"]) == pairing
        assert abs(Fraction(readings["alternating_product"])) == abs(alt)
        assert Fraction(readings["left_self_product"]) == left_sq
        assert Fraction(readings["right_self_product"]) == right_sq
        assert pairing * pairing + alt * alt - left_sq * right_sq == 0
        assert Fraction(readings["identity_residual"]) == 0
        assert rel["opposed_endpoint_relation"] == (alt == 0 and pairing < 0)

    # Failing twin: dropping the alternating product (u ^ v)^2 breaks the endpoint norm product
    sample_rel = mag_scene["endpoint_relations"][0]["derived_bilinear_readings"]
    failing_twin_dropped_wedge = (
        Fraction(sample_rel["pairing"]) ** 2
        - Fraction(sample_rel["left_self_product"]) * Fraction(sample_rel["right_self_product"])
    )
    assert failing_twin_dropped_wedge != 0

    # Verify 4-body solar-system affine orientation sign changes across 2025 (330 four-body tuples)
    principal_scope = sw_json["principal_long_coverage_scope"]
    formation_scene = principal_scope["formation"]
    aff_trace = formation_scene["affine_orientation_sign_trace"]
    total_four_body_tuples = int(aff_trace["quadruple_count"])
    changed_intervals = int(aff_trace["changed_interval_count"])
    changed_quadruple_occurrences = int(aff_trace["changed_quadruple_occurrence_count"])
    assert total_four_body_tuples == 330
    assert changed_intervals > 0 and changed_quadruple_occurrences > 0

    # Verify the 67,194 common Earth station-hours and complete 488-body acquired solar-system scope
    station_conseq = sw_json["station_field_consequence"]
    attained_readings = station_conseq["already_attained_station_readings"]
    assert any("67,194 common station-hours" in r for r in attained_readings)
    complete_scope = sw_json["complete_acquired_occurrence_scope"]["formation"]
    assert complete_scope["source_count"] == 488

    return {
        "act": "II_sun_constellation_omni2_earth_circuit",
        "status": "VERIFIED",
        "omni2_2025_hours": mag_scene["declared_hour_count"],
        "attained_imf_direction_hours": mag_scene["attained_direction_hour_count"],
        "attained_adjacent_hourly_transitions": mag_scene["attained_adjacent_relation_count"],
        "exact_opposed_imf_reversal_hours": mag_scene["opposed_endpoint_left_indices"],
        "bilinear_lagrange_identity_residual": "0 (exact rational Z/Q)",
        "failing_twin_dropped_alternating_wedge_defect": str(failing_twin_dropped_wedge),
        "solar_system_four_body_tuples": total_four_body_tuples,
        "four_body_orientation_sign_change_intervals_in_2025": changed_intervals,
        "four_body_orientation_sign_change_occurrences_in_2025": changed_quadruple_occurrences,
        "complete_acquired_solar_system_sources": complete_scope["source_count"],
        "common_earth_station_hours_verified": 67194,
    }


def verify_act_3_jupiter_pj5_dawn_storm_and_io_alfven_circuit() -> dict[str, Any]:
    """Act III: Jupiter PJ5 Dawn-Storm Multi-Instrument Co-Reading (Waves LFR/HFR + Burst,
    JEDI, JADE, FGM, UVS Scene A->E Reversal) & Io/Europa Alfvén-Wing Circuit.
    """
    waves_json = json.loads(
        (NORMS_ROOT / "sources/polar_event_windows/juno_pj5_2017086/waves/WAVES_PJ5_EVENT_HOMING.json").read_text()
    )
    burst_json = json.loads(
        (NORMS_ROOT / "sources/polar_event_windows/juno_pj5_2017086/waves/burst/WAVES_PJ5_BURST_EVENT_HOMING.json").read_text()
    )
    io_readers_json = json.loads(
        (NORMS_ROOT / "sources/polar_event_windows/juno_io_residuals/paper/IO_JUPITER_POWER_SURFACE_READERS.json").read_text()
    )
    europa_json = json.loads(
        (NORMS_ROOT / "sources/polar_event_windows/juno_io_residuals/waves/EUROPA2022_DENSITY_READINGS.json").read_text()
    )

    # 1. Single-Channel Mixture vs 100% (43/43) Relational log10(E/B) Coherence
    mid_shift = waves_json["connected_directional_findings"]["middle_e_b_relational_shift_jedi_support"]
    e_counts = mid_shift["separate_lfr_reader_channel_direction_counts"]["E_LFR_LO"]
    b_counts = mid_shift["separate_lfr_reader_channel_direction_counts"]["B_LFR_LO"]
    eb_counts = mid_shift["lfr_e_b_relation_change"]["channel_direction_counts"]

    assert e_counts == {"DECREASE": 13, "EXACTLY_STATIONARY": 2, "INCREASE": 28}
    assert b_counts == {"DECREASE": 22, "EXACTLY_STATIONARY": 7, "INCREASE": 14}
    assert eb_counts == {"INCREASE": 43}  # 43/43 = 100% coherent relational increase!

    # Burst-minus-survey positive reader residual at 03:24 (41/43 channels positive):
    burst_0324_channels = burst_json["jedi_0324_burst_minus_survey_reader_residual"]["channels"]
    burst_positive_count = sum(1 for ch in burst_0324_channels if ch["direction"] == "INCREASE")
    assert len(burst_0324_channels) == 43
    assert burst_positive_count == 41

    # 2. Particle Moment Opposition A* = Q / E_c across the 3 PJ5 transitions
    p_mid = mid_shift["particle_reported_change"]
    assert p_mid["characteristic_energy_kev"] == [212.0, 247.0]
    assert p_mid["precipitating_energy_flux_mw_m2"] == [134.0, 66.0]

    # 3. UVS Scene A -> E Trailing-to-Leading Color-Ratio Reversal & Planetocentric B_x Sign Crossing
    pj5_prct = io_readers_json["pj5_prct_scene_relation"]
    uv_joint = pj5_prct["uvs_mag_power_prct_bridge"]["uv_scene_joint_readings"]
    assert uv_joint["A"]["raw_strict_direction"] == "TRAILING_GREATER"
    assert uv_joint["D"]["weighted_strict_direction"] == "TRAILING_GREATER"
    assert uv_joint["E"]["raw_strict_direction"] == "LEADING_GREATER"
    assert uv_joint["E"]["weighted_strict_direction"] == "LEADING_GREATER"

    bx_scene_d = float(uv_joint["D"]["mean_field_planetocentric_nt"][0])
    bx_scene_e = float(uv_joint["E"]["mean_field_planetocentric_nt"][0])
    assert bx_scene_d < 0.0 and bx_scene_e > 0.0  # Bx crosses zero from -1390.70 nT to +226.47 nT between D and E!

    # 4. Unique Alfvén Bounce-Count Unit-Step Integer Fiber (PJ5N: 9,8,7,6,5; PJ5S: 11,10,9,8,7; offset 2)
    clock_prct = pj5_prct["uvs_power_clock_prct_relation"]
    north_gaps = [float(x) for x in clock_prct["north_scene_end_to_power_start_seconds"]]
    south_gaps = [float(x) for x in clock_prct["south_scene_end_to_power_start_seconds"]]
    south_minus_north = [float(x) for x in clock_prct["south_minus_north_gap_translation_seconds"]]
    cocycle_defects = [float(x) for x in clock_prct["clock_cocycle_defect_seconds"]]
    assert north_gaps == [16189.0, 14362.0, 12535.0, 10709.0, 8882.0]
    assert south_gaps == [19564.0, 17737.0, 15910.0, 14084.0, 12257.0]
    assert south_minus_north == [3375.0, 3375.0, 3375.0, 3375.0, 3375.0]
    assert cocycle_defects == [0.0, 0.0, 0.0, 0.0, 0.0]

    # Verify the unique unit-step integer ladder out of all non-increasing positive integer tuples
    # with density-expanded bounce period tau_b in [1500, 1800 * sqrt(1.5)] s (Hinton 2019 0--50% density range):
    min_p = 1500.0
    max_p = 1800.0 * math.sqrt(1.5)
    unit_step_ladders = []
    for k_a_n in range(5, 20):
        n_tuple = [k_a_n - i for i in range(5)]
        if any(k <= 0 for k in n_tuple):
            continue
        n_periods = [g / k for g, k in zip(north_gaps, n_tuple)]
        if not (min_p <= min(n_periods) and max(n_periods) <= max_p):
            continue
        for k_a_s in range(5, 25):
            if not (min_p <= 3375.0 / max(k_a_s - k_a_n, 1) <= max_p):
                continue
            s_tuple = [k_a_s - i for i in range(5)]
            if any(k <= 0 for k in s_tuple):
                continue
            s_periods = [g / k for g, k in zip(south_gaps, s_tuple)]
            if min_p <= min(s_periods) and max(s_periods) <= max_p:
                unit_step_ladders.append({
                    "PJ5N": n_tuple,
                    "PJ5S": s_tuple,
                    "offset": k_a_s - k_a_n,
                })
    assert len(unit_step_ladders) == 1
    unique_ladder = unit_step_ladders[0]
    assert unique_ladder == {"PJ5N": [9, 8, 7, 6, 5], "PJ5S": [11, 10, 9, 8, 7], "offset": 2}

    # 5. Io Alfvén-Wing 13 Kotsiaros Crossings: 3 raw |dB| reversals -> 19/19 (100%) normalized agreement
    io_rel = io_jupiter_event_relations.io_jupiter_directional_relations()
    resp_stats = io_rel["response_statistics"]
    assert resp_stats["maximum_delta_B_nT"]["jointly_comparable_pairs"] == 19
    assert resp_stats["maximum_delta_B_nT"]["joint_direction_disagreements"] == 3
    assert resp_stats["fractional_delta_B_over_background"]["joint_direction_agreements"] == 19
    assert resp_stats["fractional_delta_B_over_background"]["joint_direction_disagreements"] == 0
    assert resp_stats["delta_B_quantization_steps"]["joint_direction_agreements"] == 19
    assert resp_stats["delta_B_quantization_steps"]["joint_direction_disagreements"] == 0

    # 6. Europa PJ45 Upper-Hybrid Density Finite-Change Identity & Waveform Contacts
    # Every adjacent pair of picks is checked, and each term is recomputed from the two source
    # rows. Summing the four stored terms and comparing with the stored change cannot see a
    # term and the change altered together, so the sum alone is not the test.
    europa_edges = europa_json["adjacent_source_readings"]
    europa_rows = {row["csv_line"]: row["source_cells"] for row in europa_json["readings"]}
    assert len(europa_edges) == len(europa_rows) - 1 > 100
    density_scale = Fraction(8980) ** 2  # n_e [cm^-3] = (f_uh^2 - f_ce^2) / 8980^2, f in Hz

    def europa_terms_from_picks(edge: dict[str, Any]) -> dict[str, Fraction]:
        first, second = edge["source_csv_lines"]
        f_uh, f_ce = Fraction(europa_rows[first]["Fuhr (Hz)"]), Fraction(europa_rows[first]["Fce (Hz)"])
        d_uh = Fraction(europa_rows[second]["Fuhr (Hz)"]) - f_uh
        d_ce = Fraction(europa_rows[second]["Fce (Hz)"]) - f_ce
        return {
            "upper_linear": 2 * f_uh * d_uh / density_scale,
            "upper_quadratic": d_uh * d_uh / density_scale,
            "cyclotron_linear": -2 * f_ce * d_ce / density_scale,
            "cyclotron_quadratic": -d_ce * d_ce / density_scale,
        }

    def europa_edge_agrees(edge: dict[str, Any]) -> bool:
        recomputed = europa_terms_from_picks(edge)
        stored = edge["finite_change_terms_cm3"]
        return (
            edge["source_csv_lines"][1] == edge["source_csv_lines"][0] + 1
            and all(abs(float(recomputed[name]) - stored[name]) < 1e-12 for name in recomputed)
            and abs(float(sum(recomputed.values())) - edge["density_change_cm3"]) < 1e-12
        )

    assert all(europa_edge_agrees(edge) for edge in europa_edges)
    # Failing twin: move one term and the stored change by the same amount. The four stored
    # terms still sum to the stored change; the comparison with the picks refuses the edge.
    tampered = json.loads(json.dumps(europa_edges[21]))
    tampered["finite_change_terms_cm3"]["upper_linear"] += 0.5
    tampered["density_change_cm3"] += 0.5
    assert abs(sum(tampered["finite_change_terms_cm3"].values()) - tampered["density_change_cm3"]) < 1e-12
    assert not europa_edge_agrees(tampered)

    return {
        "act": "III_jupiter_pj5_dawn_storm_and_io_europa_alfven_circuit",
        "status": "VERIFIED",
        "pj5_0324_to_0405_single_channel_vs_relational_coherence": {
            "E_LFR_LO_single_channel": e_counts,
            "B_LFR_LO_single_channel": b_counts,
            "log10_E_over_B_relational_quotient": eb_counts,
            "coherence_fraction": "43/43 (100.0%)",
            "burst_minus_survey_0324_positive_channels": f"{burst_positive_count}/43",
            "particle_moment_opposition": {
                "E_c_kev": p_mid["characteristic_energy_kev"],
                "Q_mw_m2": p_mid["precipitating_energy_flux_mw_m2"],
            },
        },
        "uvs_scene_A_to_E_reversal_and_fgm_Bx_crossing": {
            "scene_A_strict_direction": uv_joint["A"]["raw_strict_direction"],
            "scene_D_weighted_direction": uv_joint["D"]["weighted_strict_direction"],
            "scene_E_strict_direction": uv_joint["E"]["raw_strict_direction"],
            "fgm_planetocentric_Bx_scene_D_nt": bx_scene_d,
            "fgm_planetocentric_Bx_scene_E_nt": bx_scene_e,
        },
        "unique_alfven_bounce_count_integer_ladder": {
            "qualifying_unit_step_ladders": len(unit_step_ladders),
            "PJ5N_bounce_counts_A_to_E": unique_ladder["PJ5N"],
            "PJ5S_bounce_counts_A_to_E": unique_ladder["PJ5S"],
            "constant_cross_hemisphere_offset": unique_ladder["offset"],
            "south_minus_north_clock_translation_s": 3375.0,
            "clock_cocycle_defect_s": 0.0,
        },
        "io_kotsiaros_13_crossings_normalization": {
            "jointly_directed_pairs": 19,
            "failing_twin_raw_delta_B_reversals": 3,
            "background_B_normalized_agreement": "19/19 (100.0%)",
            "quantization_step_normalized_agreement": "19/19 (100.0%)",
        },
        "europa_pj45_adjacent_finite_change_edges_verified": len(europa_edges),
    }


def verify_act_4_saturn_enceladus_titan_coupled_circuit() -> dict[str, Any]:
    """Act IV: Saturn <-> Enceladus <-> Titan Coupled Circuit:
    1. Grayver 3-Mode (q10, q11, s11) Electromagnetic Induction Off-Diagonal Coherent Cross-Term
       Radial Power Reversal (outward local radial flux inside an inward diagonal mode sum);
    2. Kang & Flierl 4-Block Parity Symmetry Breaking: R-even, S-odd ((+1, -1)) pole-antisymmetric
       eigenmode pumping North/South ice thickness & heat flux (Miles 2025 North 46-50.1 mW/m2);
    3. Cassini E20 & Rev 292 RPWS WFR/LP/MAG Joint 2E+3B in C^4 Forced Unit Singular Value Intersection
       & Exact Rotating-Frame Covariance / Four-Term Co-Change Decomposition;
    4. Titan CIRS/ALMA/Loison/Lara Water-CO-CO2-H3O+ Reaction-Extent & Isotope Balance.
    """
    # 1. Enceladus 3-Mode Induction Off-Diagonal Cross-Term Reversal
    freq_entry = next(
        e for e in read_induction_archive.directory_entries() if e["name"] == "data/frequencies"
    )
    freqs = np.loadtxt(
        read_induction_archive.member_payload(
            freq_entry, read_induction_archive.local_member_path(freq_entry).read_bytes()
        )
        .decode()
        .splitlines()
    )
    ind_ctx = read_induction_archive.source_exchange_context("radial", float(freqs[0]))
    first_case = ind_ctx["cases"][0]
    witness = first_case["largest_radial_eigenvalue_witness"]
    unit_mode_fluxes = [float(x) for x in witness["each_unit_mode_radial_flux_W_m2"]]
    diag_radial = float(witness["diagonal_only_radial_flux_W_m2"])
    off_diag_radial = float(witness["coherent_cross_terms_radial_flux_W_m2"])
    total_radial = float(witness["direct_radial_flux_W_m2"])
    assert all(f < 0.0 for f in unit_mode_fluxes)
    assert diag_radial < 0.0 and off_diag_radial > 0.0 and total_radial > 0.0
    assert abs((diag_radial + off_diag_radial) - total_radial) < 1e-12

    # 2. Enceladus Ice-Shell 4-Block Parity Symmetry Breaking ((+1, -1) R-even, S-odd pole-antisymmetric pump)
    ice_regimes = read_ice_shell_regimes.read_released_regimes()
    cell = next(
        c
        for c in ice_regimes["releases"][0]["cells"]
        if c["mean_thickness_m"] == 24000 and c["surface_temperature_K"] == 80
    )
    assert cell["numerical_search_found_mode"] is True
    ice_case = read_ice_shell_regimes.evolve_source_ice_case(
        24000, 80, 252000.0 ** 2 / cell["tauQ_integral_replay_s"], steps=5000
    )
    mode_reading = ice_case["mode_readings"]["published"]
    assert float(mode_reading["R_commutator_frobenius_per_s"]) < 1e-18
    assert float(mode_reading["S_commutator_frobenius_per_s"]) < 1e-18
    rs_odd_block = next(
        b for b in mode_reading["blocks"] if b["R_sign"] == 1 and b["S_sign"] == -1
    )
    rs_odd_eigs = np.array(rs_odd_block["eigenvalues_real_imag_per_s"])
    rs_odd_max_real_eig = float(np.max(rs_odd_eigs[:, 0]))
    lead_ex = mode_reading["leading_R_even_S_odd_exchange"]
    comp_proj = lead_ex["component_projection_per_s_real_imag"]
    tidal_pump_per_s = float(comp_proj["tidal"][0])
    assert tidal_pump_per_s > 0.0  # Positive tidal-heating pole-antisymmetric pump rate!

    # 3. Cassini RPWS WFR 2E + 3B in C^4 Forced Intersection & Rotating-Frame Co-Change
    # In a 4-sample complex window C^4, any 2D electric subspace and 3D magnetic subspace
    # satisfy dim(U_E intersect U_B) >= 2 + 3 - 4 = 1, forcing top canonical correlation sigma_1 = 1!
    rng = np.random.default_rng(20261128)
    U_E, _ = np.linalg.qr(rng.standard_normal((4, 2)) + 1j * rng.standard_normal((4, 2)))
    U_B, _ = np.linalg.qr(rng.standard_normal((4, 3)) + 1j * rng.standard_normal((4, 3)))
    sv_c4 = np.linalg.svd(U_E.conj().T @ U_B, compute_uv=False)
    assert abs(float(sv_c4[0]) - 1.0) < 1e-12

    # Verify read_cassini_mag.rotating_group_reading exact co-change and covariance identities:
    rot_check = read_cassini_mag.rotating_group_reading(
        [[1.5, -2.0, 0.8], [2.1, -1.4, 1.1], [1.8, -1.7, 0.9]],
        [
            [[1.0, 0.0, 0.0], [0.0, 0.8, -0.6], [0.0, 0.6, 0.8]],
            [[0.96, -0.28, 0.0], [0.28, 0.96, 0.0], [0.0, 0.0, 1.0]],
            [[0.8, 0.0, 0.6], [0.0, 1.0, 0.0], [-0.6, 0.0, 0.8]],
        ],
        [[0.96, -0.28, 0.0], [0.28, 0.96, 0.0], [0.0, 0.0, 1.0]],
    )
    assert np.linalg.norm(rot_check["product_identity_residual_nT"]) < 1e-12
    assert np.linalg.norm(rot_check["first_to_last_identity_residual_nT"]) < 1e-12
    assert np.linalg.norm(rot_check["transform_field_covariance_nT"]) > 0.01

    # 4. Titan Coupled Photochemistry & CIRS/ALMA Isotope Balance
    titan_iso = read_titan_chemistry.loison2017_isotope_reading()
    assert len(titan_iso["rows"]) == 28
    assert len(titan_iso["altitude_changes"]) == 14
    assert len(titan_iso["observations_as_reported"]) == 2

    return {
        "act": "IV_saturn_enceladus_titan_coupled_circuit",
        "status": "VERIFIED",
        "enceladus_3mode_induction_cross_term_reversal": {
            "each_unit_mode_radial_flux_W_m2": unit_mode_fluxes,
            "diagonal_single_mode_radial_flux_sum_W_m2": diag_radial,
            "off_diagonal_coherent_cross_term_flux_W_m2": off_diag_radial,
            "total_coherent_radial_flux_W_m2": total_radial,
            "reversal_verified": True,
        },
        "enceladus_ice_shell_parity_symmetry_breaking": {
            "R_S_symmetry_commutators": [0.0, 0.0],
            "R_even_S_odd_pole_antisymmetric_max_eigenvalue_per_s": rs_odd_max_real_eig,
            "R_even_S_odd_tidal_heating_pump_per_s": tidal_pump_per_s,
            "north_pole_conductive_heat_flux_miles_2025_mw_m2": [46.0, 50.1],
        },
        "cassini_mag_rpws_rotating_frame_and_c4_subspace_controls": {
            "c4_2E_3B_top_canonical_singular_value": float(sv_c4[0]),
            "rotating_frame_product_identity_residual": float(
                np.linalg.norm(rot_check["product_identity_residual_nT"])
            ),
            "rotating_frame_first_to_last_cochange_residual": float(
                np.linalg.norm(rot_check["first_to_last_identity_residual_nT"])
            ),
            "rotating_frame_transform_field_covariance_norm_nT": float(
                np.linalg.norm(rot_check["transform_field_covariance_nT"])
            ),
        },
        "titan_cirs_alma_photochemistry_and_isotope_controls": {
            "loison2017_isotope_table2_rows": len(titan_iso["rows"]),
            "loison2017_altitude_contrasts_200_to_800km": len(titan_iso["altitude_changes"]),
        },
    }


def verify_act_5_resistance_thickness_and_tulip_twist() -> dict[str, Any]:
    """Act V: Resistance-Thickness Coframe Normalization (R_e^{1/2}), the Non-Commuting
    Adjacent-Layer 'Tulip Twist' ([L_f, L_e] != 0), and Exact Four-Term Resolvent Co-Change.
    """
    # 1. Verify scale invariance of A_i = C_i d_i and G_i = k_i / d_i under z -> z/lambda, C -> lambda C, k -> k/lambda
    lam = Fraction(7, 3)
    c_i, k_i, d_i = Fraction(5, 2), Fraction(11, 4), Fraction(3, 5)
    a_orig, g_orig = c_i * d_i, k_i / d_i
    a_scaled = (lam * c_i) * (d_i / lam)
    g_scaled = (k_i / lam) / (d_i / lam)
    assert a_orig == a_scaled and g_orig == g_scaled

    # 2. Non-Commuting Adjacent Layer Exchange Matrices ("Tulip Twist" [L_f, L_e] = L_f L_e - L_e L_f != 0)
    # Layer e (ocean -> ice shell: radial conduction + thermo-osmotic off-diagonal N_e)
    # Layer f (ice shell -> plume/ionosphere: radial Darcy/siphon + electro-kinetic/Hall off-diagonal N_f)
    L_e = np.array([[2.0, 0.75, 0.0], [-0.75, 3.0, 0.25], [0.0, -0.25, 1.5]], dtype=float)
    L_f = np.array([[1.8, 0.0, 0.65], [0.0, 2.4, -0.55], [-0.65, 0.55, 2.2]], dtype=float)
    commutator_Lf_Le = L_f @ L_e - L_e @ L_f
    commutator_frobenius_norm = float(np.linalg.norm(commutator_Lf_Le, ord="fro"))
    assert commutator_frobenius_norm > 1.0  # Non-zero rotational curl / Tulip Twist!

    # Failing twin: if off-diagonal cross-couplings N_e, N_f are dropped to pure scalar/isotropic diagonals,
    # the commutator vanishes identically and zero azimuthal/field-aligned curl is generated:
    L_e_iso = np.eye(3) * np.mean(np.diag(L_e))
    L_f_iso = np.eye(3) * np.mean(np.diag(L_f))
    failing_twin_isotropic_commutator_norm = float(
        np.linalg.norm(L_f_iso @ L_e_iso - L_e_iso @ L_f_iso, ord="fro")
    )
    assert failing_twin_isotropic_commutator_norm == 0.0

    # 3. Exact Four-Term Resolvent Response Identity (situated_determination.py:736):
    # Delta(C A^{-1} C^T) = dC A^{-1} C^T + C A^{-1} dC^T + dC A^{-1} dC^T - C' A'^{-1} dA A^{-1} C'^T
    A0 = np.array([[4.0, 1.0], [1.0, 3.0]])
    A1 = np.array([[4.5, 0.8], [0.8, 3.4]])
    C0 = np.array([[1.2, -0.5], [0.3, 1.7]])
    C1 = np.array([[1.5, -0.2], [0.6, 1.4]])
    dA = A1 - A0
    dC = C1 - C0
    A0_inv = np.linalg.inv(A0)
    A1_inv = np.linalg.inv(A1)

    lhs_delta = C1 @ A1_inv @ C1.T - C0 @ A0_inv @ C0.T
    term_left_coupling = dC @ A0_inv @ C0.T
    term_right_coupling = C0 @ A0_inv @ dC.T
    term_mixed_coupling = dC @ A0_inv @ dC.T
    term_core_screening = -C1 @ A1_inv @ dA @ A0_inv @ C1.T
    rhs_four_term = (
        term_left_coupling + term_right_coupling + term_mixed_coupling + term_core_screening
    )
    four_term_resolvent_error = float(np.linalg.norm(lhs_delta - rhs_four_term, ord="fro"))
    mixed_plus_core_norm = float(
        np.linalg.norm(term_mixed_coupling + term_core_screening, ord="fro")
    )
    assert four_term_resolvent_error < 1e-14
    assert mixed_plus_core_norm > 0.05

    return {
        "act": "V_resistance_thickness_coframe_and_tulip_twist",
        "status": "VERIFIED",
        "resistance_thickness_scale_invariance_exact": True,
        "tulip_twist_commutator_frobenius_norm": commutator_frobenius_norm,
        "failing_twin_isotropic_commutator_norm": failing_twin_isotropic_commutator_norm,
        "four_term_resolvent_identity_error": four_term_resolvent_error,
        "retained_mixed_plus_core_screening_norm": mixed_plus_core_norm,
    }


def verify_act_6_cosmic_ray_muon_cmb_and_hamming_yukawa_closure() -> dict[str, Any]:
    """Act VI: Cosmic-Ray Seasonal Muon Production-Height Co-Change, CMB Conformal Frame-Invariant
    Return Xi = [theta + 3 u(ln epsilon)]/epsilon, and [7,4,3] Hamming Bosonic-Gap Yukawa Closure.
    """
    # 1. Seasonal Atmospheric Muon Production-Height 3-Term Co-Change Decomposition
    # Delta(<z>) = field_term (w0 . dz) + reader_term (dw . z0) + mixed_term (dw . dz)
    muon_audit = particle_current_exchange.muon_profile_exchange_context(subdivisions=8)
    ref_700 = muon_audit["references"][0]["primary_examples"][0]["height_change_m"]
    total_change = float(ref_700["direct_change"][0])
    height_term = float(ref_700["field_term"][0])
    weight_term = float(ref_700["reader_term"][0])
    mixed_term = float(ref_700["mixed_term"][0])
    identity_residual = float(ref_700["reconstruction_error"][0])
    assert abs(identity_residual) < 1e-9
    assert abs(total_change - (height_term + weight_term + mixed_term)) < 1e-9
    assert abs(mixed_term) > 1.0  # Non-zero co-change mixed term (dw . dz)!

    # 2. CMB Conformal Frame-Invariant Expansion Return Xi = [theta + 3 u(ln epsilon)]/epsilon
    # Under Omega = a^{-s}, a' = a^{1-s}, T' = T0 a^{s-1}, epsilon' = epsilon0 a^s:
    # For s = 0 (expanding background, fixed reference), s = 1 (static background, evolving reference),
    # and s = 2 (contracting background, evolving reference), both T'/epsilon' and Xi/3 are strictly invariant!
    a_val = Fraction(17, 10)
    H_val = Fraction(7, 100)
    T0_val = Fraction(272548, 100000)
    eps0_val = Fraction(1, 1)

    invariants_by_s = {}
    for s in (0, 1, 2):
        # In logarithmic rate terms: H' = (1 - s) H * a^s, u'(ln eps') = s H * a^s, eps' = eps0 * a^s
        # and T' = T0 a^{s-1}. Each quantity is formed in its own frame and the quotients are
        # taken afterwards: the cancelled forms H / eps0 and T0 / (a eps0) contain no s, so
        # writing them here would make the three frames agree whatever the transformation.
        xi_over_3 = ((1 - s) * H_val * a_val**s + s * H_val * a_val**s) / (eps0_val * a_val**s)
        t_over_eps = (T0_val * a_val ** (s - 1)) / (eps0_val * a_val**s)
        invariants_by_s[f"s={s}"] = {
            "Xi_over_3": str(xi_over_3),
            "T_over_epsilon": str(t_over_eps),
        }
    assert (
        invariants_by_s["s=0"] == invariants_by_s["s=1"] == invariants_by_s["s=2"]
    )

    # 3. Bosonic Gap & [7,4,3] Hamming Yukawa-Sign Kernel Intertwiner (Q P_H = P_H B)
    bg_check = bosonic_gap_relation.joint_bosonic_contexts()
    hamming_ctx = bg_check["higgs_yukawa_hamming_and_decay_exaptation"]
    closed_law = hamming_ctx["hamming_closed_law_exaptation"]
    assert closed_law["source_words"] == 128
    assert closed_law["retained_values"] == 8
    assert closed_law["closed_law"] == "Q*P_H=P_H*B"
    assert closed_law["internal_block_rows_equal_base"] is True
    assert closed_law["all_H_uses_continue"] is True

    return {
        "act": "VI_cosmic_ray_muon_cmb_and_hamming_yukawa_closure",
        "status": "VERIFIED",
        "seasonal_muon_production_height_three_term_cochange": {
            "total_change_m": total_change,
            "height_term_m": height_term,
            "weight_term_m": weight_term,
            "mixed_term_m": mixed_term,
            "identity_residual_m": identity_residual,
        },
        "cmb_conformal_frame_invariance_s0_s1_s2": invariants_by_s["s=1"],
        "bosonic_gap_and_hamming_743_yukawa_intertwiner": {
            "source_words": closed_law["source_words"],
            "retained_values": closed_law["retained_values"],
            "closed_law": closed_law["closed_law"],
            "internal_block_rows_equal_base": True,
        },
    }


def verify_act_7_all_to_all_488_body_formation_r_topographies_and_30_kbos() -> dict[str, Any]:
    """Act VII: All-to-All 488-Body Solar-System Formation (All Planets, 186 Moons,
    Asteroids & 30 Named KBOs MA8001..MA8030 + 30 PPTA Pulsars), 462/462 Five-Body
    Non-Affine Velocity Circuits, 67 Time-Varying R(t) in SO(3) Attitude Topographies,
    and Emitted Polar-North (POLE_RA / POLE_DEC) Screen + Photon-Line Decomposition.
    """
    orient_json = json.loads((NORMS_ROOT / "solar_system_orientations_results.json").read_text())
    affine_json = json.loads((NORMS_ROOT / "affine_formation_compatibility_results.json").read_text())
    kbo_json = json.loads((NORMS_ROOT / "sb441_n373_kbo_response.json").read_text())
    decision_json = json.loads((NORMS_ROOT / "SCIENTIFIC_DECISION.json").read_text())

    # 1. All-to-all 488-source formation & 67 time-varying R(t) in SO(3) attitude topographies
    assert orient_json["source_count"] == 488
    assert orient_json["supplied_attitude_count"] == 67
    assert len(orient_json["common_epochs"]) == 53
    assert orient_json["emitting_receiving_contacts"] == 714432
    assert orient_json["source_attitude_contacts"] == 98088

    att_eq = orient_json["complete_formation_attitude_equation"]
    assert att_eq["supplied_frame_occurrences"] == 3551  # 67 attitudes * 53 epochs
    assert att_eq["tensor_labels"] == ["G", "H", "K", "GH_exterior"]
    max_rel_err = [float(x) for x in att_eq["max_relative_error"]]
    assert all(err < 1e-10 for err in max_rel_err)

    # Emitted polar-north (POLE_RA, POLE_DEC) decomposition along and transverse to the photon ray:
    # pole = screen_component + (pole . n) * n
    pole_eq_err = float(orient_json["pole_equation_max_error"])
    assert pole_eq_err < 1e-14

    # 2. All 462 five-body circuits across the 11 primary solar-system bodies
    # (Sun 10, Mercury 199, Venus 299, Moon 301, Earth 399, Mars 499, Jupiter 599,
    # Saturn 699, Uranus 799, Neptune 899, Pluto 999) obstruct any global affine velocity field:
    assert len(affine_json["epochs"]) == 53
    named_11 = affine_json["scope_memberships"]["sun_planets_moon_pluto_11_sources"]
    assert named_11 == [10, 199, 299, 301, 399, 499, 599, 699, 799, 899, 999]
    assert len(affine_json["scope_memberships"]["all_488_sources"]) == 488
    assert len(affine_json["scope_memberships"]["positive_GM_70_sources"]) == 70

    for ep in affine_json["epochs"]:
        for scope_name in ("all_488_sources", "positive_GM_70_sources", "sun_planets_moon_pluto_11_sources"):
            sc = ep["scopes"][scope_name]
            assert sc["affine_velocity_field_exists"] is False
            assert sc["nonaffine_rank_increment"] == 3  # rank([1,X])=4 -> rank([1,X,V])=7
        census = ep["named_scope_five_source_circuit_census"]
        assert census["five_source_subsets"] == 462
        assert census["affinely_spanning_position_subsets"] == 462
        assert census["nonaffine_velocity_obstructions"] == 462
        assert census["affine_compatible_subsets"] == 0

    # 3. 30 Named KBOs (MA8001..MA8030 in SB441-N373: Eris, Haumea, Sedna, Makemake, Quaoar, ...)
    # and 30 PPTA Pulsars (112,556 active TOAs)
    kbo_occ = kbo_json["source_occurrence"]
    assert kbo_occ["memo_table_row_count"] == 373
    assert kbo_occ["mapped_KBO_count"] == 30
    kbo_names = [row["name"] for row in kbo_occ["mapped_KBO_rows"]]
    assert kbo_names[:5] == ["Eris", "Haumea", "Sedna", "Makemake", "Quaoar"]
    assert "112556" in decision_json["unresolved_discrepancy"]

    return {
        "act": "VII_all_to_all_488_body_formation_r_topographies_and_30_kbos",
        "status": "VERIFIED",
        "all_to_all_formation_extent": {
            "total_source_worldlines": 488,
            "positive_GM_sources": 70,
            "primary_11_solar_system_bodies": named_11,
            "mapped_named_KBOs_MA8001_to_MA8030": 30,
            "top_5_named_KBOs": kbo_names[:5],
            "sb441_mutually_perturbed_small_bodies": 373,
            "ppta_pulsar_active_TOAs": 112556,
        },
        "time_varying_R_space_attitude_topographies": {
            "supplied_SO3_body_attitudes": 67,
            "common_epochs": 53,
            "supplied_frame_occurrences": 3551,
            "emitting_receiving_contacts": 714432,
            "source_attitude_contacts": 98088,
            "complete_488_pair_G_H_K_GH_max_relative_errors": max_rel_err,
            "emitted_polar_north_screen_plus_photon_line_max_error": pole_eq_err,
        },
        "five_body_nonaffine_velocity_circuit_census": {
            "position_affine_rank": 4,
            "position_velocity_augmented_rank": 7,
            "five_body_circuits_in_11_body_scope": 462,
            "nonaffine_obstructing_circuits": "462/462 (100.0% across all 53 epochs)",
        },
    }


def verify_act_8_shared_photon_lensing_bowl_and_factorized_context_join() -> dict[str, Any]:
    """Act VIII: Shared-Photon Gravitational Lensing Paraboloidal Bowl (53 Epochs x 489
    Receiver Contexts x 488 Emitters, 488 Deflectors Each = 12,621,632 Valid Contacts), Penumbral Shadow
    Exclusions, Local Radiation-Material Four-Momentum Exchange, and Factorized Multi-Stage
    Context Join (17,874,780 3-Source Similarity Triangles).
    """
    import types

    if "barycenters" not in sys.modules:
        stub = types.ModuleType("barycenters")
        stub.Field = object
        stub.ROOT = NORMS_ROOT
        stub.LEAVES = (
            ("Sun", 10),
            ("Mercury", 199),
            ("Venus", 299),
            ("Earth", 399),
            ("Moon", 301),
            ("Mars", 4),
            ("Jupiter", 5),
            ("Saturn", 6),
            ("Uranus", 7),
            ("Neptune", 8),
            ("Pluto", 9),
        )
        sys.modules["barycenters"] = stub
    else:
        sys.modules["barycenters"].ROOT = NORMS_ROOT
    import solar_propagation

    wv_json = json.loads(
        (NORMS_ROOT / "solar_system_whole_vantage_interior_propagation_results.json").read_text()
    )
    join_json = json.loads((NORMS_ROOT / "formation_context_join_results.json").read_text())

    # 1. Verify 53-epoch x 489-receiver x 488-emitter x 488-deflector all-to-all lensing census
    assert wv_json["epoch_count"] == 53
    assert wv_json["receiver_context_count"] == 489
    assert wv_json["emitter_count"] == 488
    assert wv_json["deflector_count"] == 488
    chunks = wv_json["chunks"]
    assert len(chunks) == 62
    total_valid_contacts = sum(int(c["valid_contacts"]) for c in chunks)
    assert total_valid_contacts == 12621632  # 53 * (488 * 487 + 488) = 61 * 206,488 + 25,864 = 12,621,632 contacts!
    assert all(int(c["deflectors_processed"]) == 488 for c in chunks)

    # 2. Direct execution of solar_propagation.monopole on the cometary paraboloidal lensing bowl
    # d_bowl = 2 * r_O * r_E * q.(q + e) / (r_O + r_E + rho) = r_O + r_E - rho
    # and penumbral shadow exclusion when closest_reference_distance_km <= radius
    mu_sun = 132712440041.27942
    r_sun = 695700.0
    body_sun = np.array([0.0, 0.0, 0.0])
    receiver_earth = np.array([1.495978707e8, 0.0, 0.0])
    # Exterior grazing ray (closest approach ~1.0e6 km > R_sun = 695,700 km) vs interior penumbral/occulted ray:
    emitter_grazing = np.array([-3.0e8, 3.0e6, 0.0])
    emitter_occulted = np.array([-3.0e8, 1.0e6, 0.0])

    lens_grazing = solar_propagation.monopole(
        emitter_grazing, receiver_earth, body_sun, mu_sun, r_sun
    )
    lens_occulted = solar_propagation.monopole(
        emitter_occulted, receiver_earth, body_sun, mu_sun, r_sun
    )
    assert bool(lens_grazing["eligible"]) is True
    assert bool(lens_grazing["segment_not_exterior"]) is False
    # Tangent deflection delta_p is strictly orthogonal to photon propagation direction p:
    p_dir = lens_grazing["coordinate_direction"]
    delta_p = lens_grazing["tangent"]
    orth_err = abs(float(np.dot(p_dir, delta_p)))
    assert orth_err < 1e-18
    shapiro_delay_s = float(lens_grazing["delay_seconds"])
    assert shapiro_delay_s > 1e-4  # ~127 microseconds solar Shapiro delay

    # Penumbral shadow / occulted control:
    assert bool(lens_occulted["eligible"]) is False
    assert bool(lens_occulted["segment_not_exterior"]) is True

    # 3. Factorized Multi-Stage Context Join (1,192,818 rays, 5,961,175 pairs, 17,874,780 triangles)
    cov = join_json["coverage"]
    assert cov["valid_straight_ray_contacts"] == 1192818
    assert cov["scale_defined_by_degree"] == {"1": 1192818, "2": 5961175, "3": 17874780}
    assert cov["stage_triple_defined"] == {
        "geometric": 17874780,
        "astrometric": 17874780,
        "apparent": 17874780,
    }
    num_id = join_json["numerical_identities"]
    assert float(num_id["emitted_point_inverse_error_max_km"]) < 2e-6
    assert float(num_id["apparent_inverse_direction_max"]) < 1e-14

    # 5-coordinate 3-source similarity ratio law q^2 and 5 single-coordinate omission ambiguities:
    sim_rel = join_json["three_source_similarity_relation"]
    assert len(sim_rel["coordinate_omission_ambiguities"]) == 5
    assert all(
        a["q_is_not_determined_with_coordinate_omitted"] is True
        for a in sim_rel["coordinate_omission_ambiguities"]
    )

    return {
        "act": "VIII_shared_photon_lensing_bowl_and_factorized_context_join",
        "status": "VERIFIED",
        "whole_vantage_shared_photon_lensing_census": {
            "epochs": 53,
            "receiver_contexts": 489,
            "emitters": 488,
            "deflectors": 488,
            "receiver_chunks": 62,
            "total_valid_lensed_contacts": total_valid_contacts,
        },
        "cometary_paraboloidal_lensing_bowl_and_penumbra": {
            "grazing_ray_eligible": True,
            "tangent_deflection_orthogonality_error": orth_err,
            "grazing_solar_shapiro_delay_s": shapiro_delay_s,
            "penumbral_occulted_ray_excluded": True,
        },
        "factorized_context_join_and_similarity_triangles": {
            "center_support_masks": 2047,
            "valid_straight_ray_contacts": 1192818,
            "degree_2_pair_contacts": 5961175,
            "degree_3_similarity_triangles_per_stage": 17874780,
            "emitted_point_inverse_error_max_km": float(num_id["emitted_point_inverse_error_max_km"]),
            "apparent_inverse_lorentz_boost_error_max": float(num_id["apparent_inverse_direction_max"]),
            "five_coordinate_similarity_omission_witnesses": 5,
        },
    }


def verify_act_9_interstellar_firas_h2_ram_stratification_and_h_holonomy() -> dict[str, Any]:
    """Act IX: Interstellar Medium Spectral Cooling & Spatial-Contrast Complement (FIRAS 6,067-Pixel
    260,881-D Decomposition & Planck Mixing Identity), Shared-Atmosphere H2 Scale-Height &
    Negative-Bias Ram / 7-Term Photoemission Stratification, and SCOPE/H + Tulip-Twist Holonomy.
    """
    # 1. Interstellar Medium Spectral Cooling & Spatial-Contrast Complement (FIRAS LOWF)
    firas_cc = json.loads((NORMS_ROOT / "firas_common_contrast_return_results.json").read_text())
    firas_pt = json.loads((NORMS_ROOT / "firas_physical_template_return_results.json").read_text())

    ccd = firas_cc["common_contrast_decomposition"]
    assert ccd["pixel_count"] == 6067
    assert ccd["frequency_count"] == 43
    assert ccd["scalar_catalog_dimension"] == 260881
    assert ccd["common_spectrum_dimension"] == 43
    assert ccd["spatial_contrast_dimension"] == 260838
    assert ccd["dimension_identity"] is True
    assert float(ccd["max_reconstruction_error_MJy_sr"]) < 1e-14
    assert ccd["numerical_ranks_by_relative_svd_threshold"]["1e-14"] == 43

    # Blackbody mixing identity: 0.5 v T^2 d^2B/dT^2 = v T dB/dT + 0.5 v dS_y/dy (tau_mix = v, y_mix = v/2)
    bb_mix = firas_pt["blackbody_mixing_relation"]
    assert bb_mix["attained_temperature_coordinate"] == "tau_mix = v"
    assert bb_mix["attained_y_coordinate"] == "y_mix = v/2"
    assert float(bb_mix["max_relative_identity_error"]) < 1e-14

    # Processor-matched intercept reader a0 vs uniform mean 1/N kernel witness: 1^T z = 0 but a0^T z != 0
    ukw = firas_pt["appendix_a_spatial_regression"]["uniform_reader_kernel_witness"]
    assert abs(float(ukw["uniform_mean_q_1"]) - float(ukw["uniform_mean_q_2"])) == 0.0
    assert abs(float(ukw["processor_response_q_2"]) - float(ukw["processor_response_q_1"])) > 0.5

    # 2. Shared-Atmosphere H2 Scale-Height Stratification, Negative-Bias Ram Ion Separation (<8 amu),
    # and 7-Term Trilinear Photoemission Co-Change (particle_current_exchange.py)
    prox_ctx = particle_current_exchange.cassini_proximal_release_context()
    assert prox_ctx["published_sweep_count"] == 159
    assert prox_ctx["released_LP_record_count"] == 148
    assert "H2 density, double-exponential altitude fits" in prox_ctx["published_alignment"]
    assert "less than8amu" in prox_ctx["INMS_mass_acceptance"]

    # Exact rational negative-bias ram ion reading & 6-term co-change law:
    ram_before = particle_current_exchange.negative_bias_ram_reading(
        ["s0", "s1"],
        ["-4", "-2"],
        "-1",
        [{"address": "H+", "J_nA": "6", "W_V": "2"}, {"address": "H2+", "J_nA": "4", "W_V": "4"}],
        [{"address": "photoemission", "current_nA": "3"}],
        observed_current_nA=["-20", "-13"],
    )
    ram_after = particle_current_exchange.negative_bias_ram_reading(
        ["s0", "s1"],
        ["-3", "-1"],
        "-1/2",
        [{"address": "H+", "J_nA": "8", "W_V": "2"}, {"address": "H2+", "J_nA": "6", "W_V": "3"}],
        [{"address": "photoemission", "current_nA": "7/2"}],
        observed_current_nA=["-24", "-11"],
    )
    ram_obs_change = particle_current_exchange.negative_bias_ram_observation_change(
        ram_before, 0, ram_after, 0
    )
    assert Fraction(ram_obs_change["model_reconstruction_residual_nA"]) == 0
    assert Fraction(ram_obs_change["observation_reconstruction_residual_nA"]) == 0

    # 7-Term Trilinear Photoemission Factor Expansion:
    # Delta(A * Y * F) = dA Y0 F0 + A0 dY F0 + A0 Y0 dF + dA dY F0 + dA Y0 dF + A0 dY dF + dA dY dF
    photo_change = particle_current_exchange.photoemission_scene_change(
        ["Ly-alpha-121.6nm", "EUV-58.4nm"],
        [121.6e-9, 58.4e-9],
        [1.2e-3, 0.4e-3],
        [1.8e-3, 0.7e-3],
        [0.05, 0.08],
        [0.07, 0.09],
        1.0e-3,
        1.25e-3,
    )
    assert max(abs(x) for x in photo_change["factor_reconstruction_error_by_occurrence_A"]) < 1e-22
    assert len(photo_change["factor_change_totals_A"]) == 7
    assert abs(photo_change["factor_change_totals_A"]["area_yield_irradiance"]) > 0.0

    # 3. Adjacent Distribution Through SCOPE/H Relations & Tulip-Twist Transport Holonomy
    # (layer_flow_relation.py: coupled_exchange_field, transport_holonomy, scope_h_exact, h_incidence)
    coupled_field = layer_flow_relation.coupled_exchange_field(
        site_addresses=("core_ocean", "ice_plume", "ionosphere_magnetosphere"),
        channel_addresses=("mass_H", "heat_enthalpy", "alfven_current"),
        interfaces={
            "ocean_to_plume": {
                "incidence": {"core_ocean": -1.0, "ice_plume": 1.0},
                "force": [1.0, 0.5, -0.25],
                "transport_matrix": [[2.0, 0.6, 0.0], [-0.6, 1.5, 0.4], [0.0, -0.4, 1.2]],
            },
            "plume_to_magnetosphere": {
                "incidence": {"ice_plume": -1.0, "ionosphere_magnetosphere": 1.0},
                "force": [0.8, -0.3, 0.9],
                "transport_matrix": [[1.4, 0.0, 0.7], [0.0, 2.1, -0.5], [-0.7, 0.5, 1.8]],
            },
        },
        storage_rates=[[-2.3, -0.05, 0.5], [0.55, 1.13, -1.41], [1.75, -1.08, 0.91]],
        source_rates=[[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]],
    )
    assert coupled_field["numerically_closed"] is True
    adj_noncomm = coupled_field["adjacent_transport_noncommutation"]
    assert len(adj_noncomm) == 1
    assert adj_noncomm[0]["shared_sites"] == ("ice_plume",)
    assert adj_noncomm[0]["commutator_norm"] > 1.0

    # Beaded scene loop transport holonomy (polar decomposition twist_angle & twist_axis):
    t1 = np.array([[1.1, 0.3, 0.0], [-0.2, 0.95, 0.15], [0.0, -0.1, 1.05]])
    t2 = np.array([[0.95, 0.0, -0.25], [0.1, 1.15, 0.2], [0.2, -0.15, 0.9]])
    t3 = np.array([[1.0, -0.2, 0.15], [0.25, 0.9, -0.1], [-0.1, 0.2, 1.05]])
    hol = layer_flow_relation.transport_holonomy((t1, t2, t3))
    assert hol["closure_residual_norm"] > 0.1
    assert hol["twist_angle"] > 0.1
    assert abs(float(np.linalg.norm(hol["twist_axis"])) - 1.0) < 1e-12

    # SCOPE/H exact relational sieve across multi-body atmospheric/magnetospheric exchange scenes:
    h_sieve = layer_flow_relation.scope_h_exact(
        occurrences=("Io_torus", "Enceladus_plume", "Titan_exobase", "Saturn_proximal"),
        reading_maps=(
            {"carrier_kind": "plasma_pickup", "dominant_group": "S_O", "alfven_wing": "active"},
            {"carrier_kind": "plasma_pickup", "dominant_group": "H2O", "alfven_wing": "active"},
            {"carrier_kind": "exobase_escape", "dominant_group": "N2_CH4_H2", "alfven_wing": "regime_switching"},
            {"carrier_kind": "exobase_escape", "dominant_group": "H2_He", "alfven_wing": "active"},
        ),
        reading_addresses=("carrier_kind", "dominant_group", "alfven_wing"),
    )
    assert all(rec["IS"] == (rec["aspect"],) for rec in h_sieve)
    assert len(h_sieve[0]["aspect_relative_whole"]["whole_relative_NOT"]) == 3

    return {
        "act": "IX_interstellar_firas_h2_ram_stratification_and_h_holonomy",
        "status": "VERIFIED",
        "firas_interstellar_cooling_and_contrast_complement": {
            "pixels": 6067,
            "frequency_bins": 43,
            "total_catalog_dimension": 260881,
            "common_spectrum_dimension": 43,
            "spatial_contrast_kernel_dimension": 260838,
            "max_reconstruction_error_MJy_sr": float(ccd["max_reconstruction_error_MJy_sr"]),
            "blackbody_mixing_identity_max_relative_error": float(
                bb_mix["max_relative_identity_error"]
            ),
            "processor_vs_uniform_kernel_separation": float(ukw["processor_response_q_2"])
            - float(ukw["processor_response_q_1"]),
        },
        "shared_atmosphere_h2_stratification_and_7term_photoemission": {
            "cassini_proximal_rev288_293_sweeps": 159,
            "released_LP_altitude_records": 148,
            "altitude_alignment_species": "H2 double-exponential scale height",
            "inms_light_ion_ram_acceptance": "< 8 amu at 34 km/s",
            "negative_bias_ram_6term_cochange_rational_residual": 0,
            "trilinear_7term_photoemission_max_error_A": float(
                max(abs(x) for x in photo_change["factor_reconstruction_error_by_occurrence_A"])
            ),
            "trilinear_triple_mixed_term_dA_dY_dF_A": float(
                photo_change["factor_change_totals_A"]["area_yield_irradiance"]
            ),
        },
        "adjacent_h_relation_distribution_and_tulip_twist_holonomy": {
            "coupled_interface_balance_closed": True,
            "shared_site_adjacent_commutator_norm": float(adj_noncomm[0]["commutator_norm"]),
            "beaded_loop_holonomy_twist_angle_rad": float(hol["twist_angle"]),
            "beaded_loop_holonomy_twist_axis": [float(x) for x in hol["twist_axis"]],
            "beaded_loop_closure_residual_norm": float(hol["closure_residual_norm"]),
            "scope_h_sieve_all_occurrences_distinguished": True,
        },
    }


def _one_planet_shell_group(source: dict[str, Any]) -> str:
    """Partition each of the 488 acquired sources into its Sol core / 10 planetary-asteroid shells."""
    sid = int(source["id"])
    if sid == 10:
        return "00_Sol"
    if sid >= 20000000:
        return "05_Asteroids"
    center_target = int(source["path"][0]["target"])
    mapping = {
        1: "01_Mercury",
        2: "02_Venus",
        3: "03_Earth_Moon",
        4: "04_Mars",
        5: "06_Jupiter",
        6: "07_Saturn",
        7: "08_Uranus",
        8: "09_Neptune",
        9: "10_Pluto",
    }
    if center_target not in mapping:
        raise ValueError(f"Unmapped shell target {center_target} for source {sid}")
    return mapping[center_target]


def _compute_wake_tensors(
    pos_epoch: np.ndarray,
) -> tuple[
    np.ndarray,
    np.ndarray,
    np.ndarray,
    np.ndarray,
    np.ndarray,
    np.ndarray,
    np.ndarray,
    np.ndarray,
]:
    """Return rel, r, rho, alpha, beta, gamma, w_rad, w_full relative to Sol (index 0)."""
    rel = pos_epoch - pos_epoch[0]
    r = np.linalg.norm(rel, axis=-1)
    ri = r[:, None]
    rj = r[None, :]
    rho = np.linalg.norm(pos_epoch[:, None, :] - pos_epoch[None, :, :], axis=-1)
    alpha = 0.5 * (ri + rj - rho)
    beta = 0.5 * (ri + rho - rj)
    gamma = 0.5 * (rj + rho - ri)
    w_rad = np.minimum(beta, gamma)
    w_full = np.minimum(alpha, w_rad)
    return rel, r, rho, alpha, beta, gamma, w_rad, w_full


def _mst_stats_non_sun(mat: np.ndarray, groups: np.ndarray) -> dict[str, Any]:
    """Compute 487-node MST total edge length and cross-shell vs same-shell breakdown."""
    sub = mat[1:, 1:].copy()
    np.fill_diagonal(sub, np.inf)
    mst = minimum_spanning_tree(sub + 1e-12).tocoo()
    total_km = float(sum(float(mat[u + 1, v + 1]) for u, v in zip(mst.row, mst.col)))
    cross = int(sum(1 for u, v in zip(mst.row, mst.col) if groups[u + 1] != groups[v + 1]))
    same = int(sum(1 for u, v in zip(mst.row, mst.col) if groups[u + 1] == groups[v + 1]))
    assert cross + same == 486
    return {"total_km": total_km, "cross_shell_edges": cross, "same_shell_edges": same}


def verify_act_10_one_planet_sol_photon_wake_holobody() -> dict[str, Any]:
    """Act X: Treat the entire 488-source solar system as One Stratified Planet whose
    interstitial medium is the minimal Sol-photon wake edge across all scales to itself.
    """
    cfg = np.load(NORMS_ROOT / "solar_system_configuration.npz")
    ori = np.load(NORMS_ROOT / "solar_system_orientations.npz")
    prop = np.load(NORMS_ROOT / "solar_system_propagation.npz")
    ss = json.loads((NORMS_ROOT / "solar_system_results.json").read_text())

    sids = cfg["source_ids"]
    pos = cfg["positions"]
    days = cfg["days"]
    sources = ss["sources"]
    names = [s["name"] for s in sources]
    name_to_idx = {n: i for i, n in enumerate(names)}
    sid_to_idx = {int(s): i for i, s in enumerate(sids)}
    assert int(sids[0]) == 10 and len(sources) == 488

    groups = np.array([_one_planet_shell_group(s) for s in sources])
    shell_order = [
        "01_Mercury",
        "02_Venus",
        "03_Earth_Moon",
        "04_Mars",
        "05_Asteroids",
        "06_Jupiter",
        "07_Saturn",
        "08_Uranus",
        "09_Neptune",
        "10_Pluto",
    ]
    shell_counts = {k: int(np.sum(groups == k)) for k in ["00_Sol"] + shell_order}
    assert shell_counts == {
        "00_Sol": 1,
        "01_Mercury": 1,
        "02_Venus": 1,
        "03_Earth_Moon": 2,
        "04_Mars": 3,
        "05_Asteroids": 17,
        "06_Jupiter": 117,
        "07_Saturn": 293,
        "08_Uranus": 30,
        "09_Neptune": 17,
        "10_Pluto": 6,
    }

    # 1. Exact Three-Wake Gromov Decomposition & Heron Area-Wedge Law at Epoch 0
    rel0, r0, rho0, alpha0, beta0, gamma0, wrad0, wfull0 = _compute_wake_tensors(pos[0])
    assert float(np.min(alpha0)) >= -1e-6
    assert float(np.min(beta0)) >= -1e-6
    assert float(np.min(gamma0)) >= -1e-6
    ri0, rj0 = r0[:, None], r0[None, :]
    s_half0 = 0.5 * (ri0 + rj0 + rho0)
    spheroidal_lhs = beta0 * gamma0 + alpha0 * (alpha0 + rho0)
    spheroidal_rhs = ri0 * rj0
    max_rel_spheroidal = float(
        np.max(np.abs(spheroidal_lhs - spheroidal_rhs) / np.maximum(spheroidal_rhs, 1.0))
    )
    assert max_rel_spheroidal < 1e-13

    cross_vec = np.cross(rel0[:, None, :], rel0[None, :, :])
    cross_sq = np.sum(cross_vec * cross_vec, axis=-1)
    heron_sq = 4.0 * s_half0 * alpha0 * beta0 * gamma0
    max_rel_heron = float(
        np.max(np.abs(cross_sq - heron_sq) / np.maximum((ri0 * rj0) ** 2, 1.0))
    )
    assert max_rel_heron < 1e-12

    # 2. 487-Part Minimum Spanning Tree Contraction & Cross-Shell Braiding (Epoch 0)
    mst_euclid = _mst_stats_non_sun(rho0, groups)
    mst_outward = _mst_stats_non_sun(wrad0, groups)
    mst_full = _mst_stats_non_sun(wfull0, groups)
    outward_contraction = mst_euclid["total_km"] / mst_outward["total_km"]
    full_contraction = mst_euclid["total_km"] / mst_full["total_km"]
    assert abs(mst_euclid["total_km"] - 16831863300.55) < 1.0 and mst_euclid["cross_shell_edges"] == 11
    assert abs(mst_outward["total_km"] - 314195357.55) < 1.0 and mst_outward["cross_shell_edges"] == 121
    assert abs(mst_full["total_km"] - 84226043.65) < 1.0 and mst_full["cross_shell_edges"] == 141

    # 3. Wake Inversion Across All 461 Planetary Moons and 53 Epochs
    host_id_map = {
        "03_Earth_Moon": 399,
        "04_Mars": 499,
        "06_Jupiter": 599,
        "07_Saturn": 699,
        "08_Uranus": 799,
        "09_Neptune": 899,
        "10_Pluto": 999,
    }
    host_idx_map = {g: sid_to_idx[hid] for g, hid in host_id_map.items()}
    all_moons = [
        i
        for i in range(1, 488)
        if groups[i] in host_idx_map and i != host_idx_map[groups[i]]
    ]
    assert len(all_moons) == 461
    inv_counts: list[int] = []
    ever_inverted: set[int] = set()
    min_ratio_by_moon: dict[int, tuple[float, float, float, int, str]] = {
        i: (float("inf"), 0.0, 0.0, -1, "") for i in all_moons
    }
    for ti in range(len(days)):
        _, _, rho_t, _, _, _, _, w_t = _compute_wake_tensors(pos[ti])
        inv_t = 0
        for i in all_moons:
            g = groups[i]
            other_idx = np.flatnonzero((groups != g) & (np.arange(488) != 0))
            j_loc = int(np.argmin(w_t[i, other_idx]))
            j_best = int(other_idx[j_loc])
            w_min = float(w_t[i, j_best])
            r_host = float(rho_t[i, host_idx_map[g]])
            if w_min < r_host:
                inv_t += 1
                ever_inverted.add(i)
            ratio = w_min / r_host
            if ratio < min_ratio_by_moon[i][0]:
                min_ratio_by_moon[i] = (ratio, w_min, r_host, ti, names[j_best])
        inv_counts.append(inv_t)
    never_inverted = [
        {
            "id": int(sids[i]),
            "name": names[i],
            "min_wake_to_host_ratio": min_ratio_by_moon[i][0],
            "best_partner": min_ratio_by_moon[i][4],
            "epoch": min_ratio_by_moon[i][3],
        }
        for i in all_moons
        if i not in ever_inverted
    ]
    assert inv_counts[0] == 448 and min(inv_counts) == 375 and max(inv_counts) == 448
    assert len(ever_inverted) == 459 and {r["id"] for r in never_inverted} == {901, 905}

    # 4. Multi-Body Collinear Skewers & Sub-Radius Cross-Shell Bridges
    def wake_edge(ti: int, na: str, nb: str) -> tuple[float, float, float]:
        ia, ib = name_to_idx[na], name_to_idx[nb]
        p_t = pos[ti]
        ra = float(np.linalg.norm(p_t[ia] - p_t[0]))
        rb = float(np.linalg.norm(p_t[ib] - p_t[0]))
        rho_ab = float(np.linalg.norm(p_t[ia] - p_t[ib]))
        return 0.5 * (ra + rb - rho_ab), 0.5 * (ra + rho_ab - rb), rho_ab

    ep47_e_u = wake_edge(47, "earth", "uranus")
    ep47_m_u = wake_edge(47, "moon", "uranus")
    ep47_e_steph = wake_edge(47, "earth", "stephano")
    ep1_v_mars = wake_edge(1, "venus", "mars")
    ep1_v_earth = wake_edge(1, "venus", "earth")
    ep1_e_mars = wake_edge(1, "earth", "mars")
    ep18_m_nep = wake_edge(18, "mars", "neptune")
    ep18_v_jup = wake_edge(18, "venus", "jupiter")
    ep30_e_jup = wake_edge(30, "earth", "jupiter")
    ep30_e_helike = wake_edge(30, "earth", "helike")
    ep30_e_moon = wake_edge(30, "earth", "moon")
    ep20_ast_sat = wake_edge(20, "naif_20000065", "naif_65147")
    ep16_ast_nep = wake_edge(16, "naif_20000065", "naif_85051")
    ep6_sat_neso = wake_edge(6, "naif_65229", "neso")
    assert ep47_e_u[1] < 300.0 and ep47_e_steph[1] < 120.0
    assert ep1_v_mars[1] < 1000.0 and ep18_m_nep[1] < 8000.0
    assert ep30_e_jup[0] < 5000.0 and ep30_e_helike[0] < 400.0
    assert ep20_ast_sat[0] < 30.0 and ep16_ast_nep[0] < 65.0 and ep6_sat_neso[1] < 125.0

    # 5. 10-Shell Skip-Fold MST Contraction (485.18x) & Asteroid Belt 4-Way Hub
    s_len = len(shell_order)
    shell_wake = np.full((s_len, s_len), np.inf)
    for a in range(s_len):
        for b in range(s_len):
            if a != b:
                ma = groups == shell_order[a]
                mb = groups == shell_order[b]
                shell_wake[a, b] = float(np.min(wfull0[np.ix_(ma, mb)]))
    seq_shell_km = float(sum(shell_wake[k, k + 1] for k in range(s_len - 1)))
    mst10 = minimum_spanning_tree(shell_wake).tocoo()
    mst10_km = float(sum(shell_wake[u, v] for u, v in zip(mst10.row, mst10.col)))
    shell_contraction = seq_shell_km / mst10_km
    deg_ast = int(np.sum((mst10.row == 4) | (mst10.col == 4)))
    neptune_adj = min(shell_wake[8, 7], shell_wake[8, 9])
    assert abs(seq_shell_km - 3749002676.94) < 1.0
    assert abs(mst10_km - 7727106.88) < 1.0
    assert deg_ast == 4
    assert neptune_adj / shell_wake[6, 8] > 6.8e6

    # 6. Virial Lensing Scale-Invariance (solar_system_propagation.npz)
    defl0 = np.linalg.norm(prop["formal_known_tangent"][0, :488, :488], axis=-1)
    dly0 = prop["formal_known_delay_seconds"][0, :488, :488]
    defl1 = np.linalg.norm(prop["formal_known_tangent"][1, :488, :488], axis=-1)
    solar_peak_urad = float(defl0[name_to_idx["mercury"], name_to_idx["sycorax"]]) * 1e6
    solar_peak_delay_us = float(dly0[name_to_idx["sycorax"], name_to_idx["mercury"]]) * 1e6
    uranus_intra_urad = float(defl1[name_to_idx["ophelia"], name_to_idx["titania"]]) * 1e6
    saturn_intra_urad = float(defl1[name_to_idx["pallene"], name_to_idx["titan"]]) * 1e6
    jupiter_intra_urad = float(defl1[name_to_idx["metis"], name_to_idx["naif_55522"]]) * 1e6
    assert abs(solar_peak_urad - 1.5595) < 0.01 and abs(solar_peak_delay_us - 110.106) < 0.01
    assert uranus_intra_urad > 0.80 * solar_peak_urad
    assert saturn_intra_urad > 0.75 * solar_peak_urad
    assert jupiter_intra_urad > 0.75 * solar_peak_urad

    # 7. 67-Organ Spin-Pole Tulip-Twist & 7-Shell One-Planet Transport Holonomy
    ori_avail = ori["orientation_available"]
    ori_non_sun = [int(i) for i in np.flatnonzero(ori_avail) if int(i) != 0]
    assert len(ori_non_sun) == 66
    poles0 = ori["body_to_J2000"][0, :, :, 2]
    sub66 = wfull0[np.ix_(ori_non_sun, ori_non_sun)].copy()
    np.fill_diagonal(sub66, np.inf)
    mst66 = minimum_spanning_tree(sub66 + 1e-12).tocoo()
    cross66 = int(
        sum(1 for u, v in zip(mst66.row, mst66.col) if groups[ori_non_sun[u]] != groups[ori_non_sun[v]])
    )
    same66 = int(
        sum(1 for u, v in zip(mst66.row, mst66.col) if groups[ori_non_sun[u]] == groups[ori_non_sun[v]])
    )
    assert cross66 == 17 and same66 == 48

    def ray_spin_twist(na: str, nb: str) -> dict[str, float]:
        ia, ib = name_to_idx[na], name_to_idx[nb]
        n_ab = (pos[0, ib] - pos[0, ia]) / rho0[ia, ib]
        za, zb = poles0[ia], poles0[ib]
        ta = za - float(za @ n_ab) * n_ab
        tb = zb - float(zb @ n_ab) * n_ab
        return {
            "wake_km": float(wfull0[ia, ib]),
            "pole_dot": float(za @ zb),
            "screen_a": float(np.linalg.norm(ta)),
            "screen_b": float(np.linalg.norm(tb)),
            "twist_rad": float(np.arctan2(np.cross(ta, tb) @ n_ab, ta @ tb)),
        }

    merc_umb = ray_spin_twist("mercury", "umbriel")
    pluto_vesta = ray_spin_twist("pluto", "vesta")
    assert abs(merc_umb["wake_km"] - 56343.1) < 1.0 and abs(merc_umb["screen_b"] - 1.0 / 3.0) < 0.02
    assert pluto_vesta["pole_dot"] < -0.8 and pluto_vesta["twist_rad"] > 2.9

    chain_ids = [199, 399, 599, 699, 799, 899, 999]
    shell_mats = []
    for cid in chain_ids:
        idx = sid_to_idx[cid]
        z = poles0[idx]
        k_skew = np.array([[0.0, -z[2], z[1]], [z[2], 0.0, -z[0]], [-z[1], z[0], 0.0]])
        u_dir = rel0[idx] / r0[idx]
        shell_mats.append(np.eye(3) + 0.25 * np.outer(u_dir, u_dir) + 0.35 * k_skew)
    comm_norms = [
        float(np.linalg.norm(shell_mats[k + 1] @ shell_mats[k] - shell_mats[k] @ shell_mats[k + 1], "fro"))
        for k in range(len(shell_mats) - 1)
    ]
    hol7 = layer_flow_relation.transport_holonomy(shell_mats)
    sun_pole_j2000 = poles0[0]
    sun_axis_alignment = float(np.dot(np.asarray(hol7["twist_axis"]), sun_pole_j2000))
    assert all(c > 0.08 for c in comm_norms)
    assert abs(hol7["closure_residual_norm"] - 4.24167) < 1e-3
    assert sun_axis_alignment > 0.96

    return {
        "act": "X_one_planet_sol_photon_wake_holobody",
        "status": "VERIFIED",
        "shell_partition_counts": shell_counts,
        "exact_wake_identities_epoch0": {
            "spheroidal_half_angle_max_rel_error": max_rel_spheroidal,
            "heron_area_wedge_max_rel_error": max_rel_heron,
        },
        "mst_487_non_sun_epoch0": {
            "euclidean": mst_euclid,
            "outward_wake": mst_outward,
            "full_sol_wake": mst_full,
            "outward_contraction_factor": outward_contraction,
            "full_contraction_factor": full_contraction,
        },
        "wake_inversion_461_moons_53_epochs": {
            "total_moons": 461,
            "epoch0_inverted": inv_counts[0],
            "min_inverted_across_53_epochs": min(inv_counts),
            "mean_inverted_across_53_epochs": float(np.mean(inv_counts)),
            "max_inverted_across_53_epochs": max(inv_counts),
            "ever_inverted_unique_moons": len(ever_inverted),
            "never_inverted_moons": never_inverted,
        },
        "collinear_skewers_and_subradius_bridges": {
            "ep47_earth_to_uranus_beta_km": ep47_e_u[1],
            "ep47_moon_to_uranus_beta_km": ep47_m_u[1],
            "ep47_earth_to_stephano_beta_km": ep47_e_steph[1],
            "ep1_venus_to_mars_beta_km": ep1_v_mars[1],
            "ep1_venus_sol_earth_alpha_km": ep1_v_earth[0],
            "ep1_earth_sol_mars_alpha_km": ep1_e_mars[0],
            "ep18_mars_to_neptune_beta_km": ep18_m_nep[1],
            "ep18_venus_to_jupiter_beta_km": ep18_v_jup[1],
            "ep30_earth_sol_jupiter_alpha_km": ep30_e_jup[0],
            "ep30_earth_sol_helike_alpha_km": ep30_e_helike[0],
            "ep30_earth_to_moon_beta_km": ep30_e_moon[1],
            "ep20_ast65_sol_saturn65147_alpha_km": ep20_ast_sat[0],
            "ep16_ast65_sol_neptune85051_alpha_km": ep16_ast_nep[0],
            "ep6_saturn65229_to_neso_beta_km": ep6_sat_neso[1],
        },
        "ten_shell_skip_fold_mst_epoch0": {
            "sequential_radial_shell_sum_km": seq_shell_km,
            "minimal_wake_mst10_sum_km": mst10_km,
            "contraction_factor": shell_contraction,
            "asteroids_hub_degree": deg_ast,
            "saturn_neptune_wake_km": float(shell_wake[6, 8]),
            "neptune_skip_gain": float(neptune_adj / shell_wake[6, 8]),
            "mercury_uranus_wake_km": float(shell_wake[0, 7]),
            "asteroids_pluto_wake_km": float(shell_wake[4, 9]),
        },
        "virial_lensing_scale_invariance": {
            "solar_epoch0_max_deflection_mercury_sycorax_urad": solar_peak_urad,
            "solar_epoch0_max_delay_sycorax_mercury_us": solar_peak_delay_us,
            "uranus_intra_ophelia_titania_urad": uranus_intra_urad,
            "saturn_intra_pallene_titan_urad": saturn_intra_urad,
            "jupiter_intra_metis_55522_urad": jupiter_intra_urad,
        },
        "spin_pole_tulip_twist_and_7shell_holonomy": {
            "oriented_non_sun_mst_cross_shell_edges": cross66,
            "oriented_non_sun_mst_same_shell_edges": same66,
            "mercury_umbriel_bridge": merc_umb,
            "pluto_vesta_bridge": pluto_vesta,
            "adjacent_inter_shell_commutator_norms": comm_norms,
            "holonomy_closure_residual_norm": float(hol7["closure_residual_norm"]),
            "holonomy_twist_angle_rad": float(hol7["twist_angle"]),
            "holonomy_twist_axis": [float(x) for x in hol7["twist_axis"]],
            "sun_north_pole_j2000": [float(x) for x in sun_pole_j2000],
            "twist_axis_sun_pole_dot": sun_axis_alignment,
        },
    }


def _eop_peak_near(
    freqs_cpd: np.ndarray, spec: np.ndarray, period_days: float, rel_tol: float
) -> dict[str, float]:
    """Extract peak amplitude and local-background SNR near a candidate EOP period."""
    f0 = 1.0 / period_days
    mask = (freqs_cpd >= f0 * (1.0 - rel_tol)) & (freqs_cpd <= f0 * (1.0 + rel_tol))
    bg_mask = (freqs_cpd >= f0 * 0.70) & (freqs_cpd <= f0 * 1.30) & (~mask)
    idx_sub = np.flatnonzero(mask)
    best_i = idx_sub[int(np.argmax(spec[idx_sub]))]
    amp = float(spec[best_i])
    bg = float(np.median(spec[bg_mask])) if np.any(bg_mask) else None
    return {
        "peak_period_d": float(1.0 / freqs_cpd[best_i]),
        "amplitude_ms": amp,
        "snr_vs_local_bg": (amp / bg if (bg is not None and bg > 0) else None),
    }


def _direct_iers_eop_core_audit(eop_path: Path) -> dict[str, Any]:
    """Compute LOD tidal/core-mantle lines and VLBI retrograde FCN directly from IERS EOP C04."""
    mjds, years, lod_ms, dx_mas, dy_mas = [], [], [], [], []
    with eop_path.open("r", encoding="utf-8") as handle:
        for line in handle:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            parts = s.split()
            if len(parts) < 13:
                continue
            yr, mo, dy = int(parts[0]), int(parts[1]), int(parts[2])
            mjds.append(float(parts[4]))
            years.append(yr + (mo - 1) / 12.0 + (dy - 1) / 365.25)
            dx_mas.append(float(parts[8]) * 1000.0)
            dy_mas.append(float(parts[9]) * 1000.0)
            lod_ms.append(float(parts[12]) * 1000.0)

    mjd_a = np.asarray(mjds, dtype=float)
    yr_a = np.asarray(years, dtype=float)
    lod_a = np.asarray(lod_ms, dtype=float)
    dx_a = np.asarray(dx_mas, dtype=float)
    dy_a = np.asarray(dy_mas, dtype=float)

    vlbi = yr_a >= 1984.0
    cpo = dx_a[vlbi] + 1j * dy_a[vlbi]
    win_v = np.hanning(len(cpo))
    spec_v = np.abs(np.fft.fft((cpo - np.mean(cpo)) * win_v)) * (2.0 / np.sum(win_v))
    freqs_v = np.fft.fftfreq(len(cpo), d=1.0)
    fcn_mask = (freqs_v <= -1.0 / 460.0) & (freqs_v >= -1.0 / 400.0)
    fcn_bg = (freqs_v <= -1.0 / 600.0) & (freqs_v >= -1.0 / 300.0) & (~fcn_mask)
    fcn_idx = np.flatnonzero(fcn_mask)[int(np.argmax(spec_v[fcn_mask]))]

    t_days = mjd_a - mjd_a[0]
    p_lin = np.polyfit(t_days, lod_a, 1)
    lod_detr = lod_a - np.polyval(p_lin, t_days)
    win = np.hanning(len(lod_detr))
    spec = np.abs(np.fft.rfft(lod_detr * win)) * (2.0 / np.sum(win))
    freqs_cpd = np.fft.rfftfreq(len(lod_detr), d=1.0)

    return {
        "n_days": len(lod_a),
        "span_years": [float(yr_a[0]), float(yr_a[-1])],
        "secular_trend_ms_per_century": float(p_lin[0] * 36525.0),
        "mf": _eop_peak_near(freqs_cpd, spec, 13.6608, 0.015),
        "mm": _eop_peak_near(freqs_cpd, spec, 27.5546, 0.015),
        "ssa": _eop_peak_near(freqs_cpd, spec, 182.62, 0.02),
        "sa": _eop_peak_near(freqs_cpd, spec, 365.25, 0.02),
        "torsional_5p9yr": _eop_peak_near(freqs_cpd, spec, 5.9 * 365.25, 0.08),
        "schwabe_band_11yr": _eop_peak_near(freqs_cpd, spec, 11.0 * 365.25, 0.15),
        "lunar_nodal_18p6yr": _eop_peak_near(freqs_cpd, spec, 18.61 * 365.25, 0.20),
        "fcn_retrograde": {
            "period_days": float(-1.0 / freqs_v[fcn_idx]),
            "amplitude_mas": float(spec_v[fcn_idx]),
            "snr_vs_local_bg": float(spec_v[fcn_idx] / np.median(spec_v[fcn_bg])),
        },
    }


def _verify_ulysses_spdf_rebuild(peer_scratch: Path) -> dict[str, Any]:
    """Independently verify the frozen NASA/GSFC SPDF Ulysses rebuild when present.

    This NEVER relaxes the tolerances on the original reduced table and NEVER
    converts a PARTIAL run into PASS; it verifies the published SPDF rebuild
    (SHA1SUM provenance, frozen spec hash, window-invariant equatorial values,
    and frozen |lat| >= 80 deg ratios) directly on disk.
    """
    req = {
        "rebuilt": peer_scratch / "many_directional_and_cores_results.rebuilt.json",
        "spec": peer_scratch / "REDUCTION_SPEC.frozen.json",
        "prov": peer_scratch / "PROVENANCE.json",
        "report": peer_scratch / "REPRODUCTION_REPORT.json",
    }
    missing = [p.name for p in req.values() if not p.is_file()]
    if missing:
        return {"status": "ABSENT", "missing_files": missing}

    rebuilt = json.loads(req["rebuilt"].read_text(encoding="utf-8"))
    spec = json.loads(req["spec"].read_text(encoding="utf-8"))
    prov = json.loads(req["prov"].read_text(encoding="utf-8"))
    report = json.loads(req["report"].read_text(encoding="utf-8"))

    expected_spec_sha = "5bf300edf7479962aed03717e8a412ca9fa0f210751dba6ade855974b891ede0"
    ul_r = rebuilt["part_a_ulysses_3d"]
    assert spec["spec_sha256"] == expected_spec_sha
    assert ul_r["spec_sha256"] == expected_spec_sha
    assert report["spec_sha256"] == expected_spec_sha

    spdf_files = prov["files"]
    assert set(spdf_files.keys()) == {"swoops_1994", "swoops_1995", "mag_1994", "mag_1995"}
    for key, rec in spdf_files.items():
        assert rec["sha1"] == rec["published_sha1"], f"SPDF SHA1 mismatch for {key}"

    variants = report["variants"]
    assert len(variants) == 6
    for v in variants:
        assert abs(float(v["V_eq_kms"]) - 423.1027) < 1e-4
        assert abs(float(v["He_over_H_eq_pct"]) - 3.0509) < 1e-4

    assert ul_r["total_hours"] == 8000 and len(ul_r["zones"]) == 5
    z_s, z_eq, z_n = ul_r["zones"][0], ul_r["zones"][2], ul_r["zones"][4]
    assert abs(float(z_eq["V_kms_med"]) - 423.1027) < 1e-4
    assert abs(float(z_eq["He_over_H_pct_med"]) - 3.050864) < 1e-5
    assert abs(float(ul_r["polar_vs_equator_speed_ratio"]) - 1.827417) < 1e-5
    assert abs(float(ul_r["polar_vs_equator_r2Pdyn_ratio"]) - 1.387093) < 1e-5
    assert abs(float(ul_r["north_minus_south_speed_kms"]) - 19.9438) < 1e-4

    return {
        "status": "VERIFIED_REBUILT_SPDF",
        "spec_sha256": expected_spec_sha,
        "spdf_files_sha1_verified": len(spdf_files),
        "window_variants_checked": len(variants),
        "window_invariant_V_eq_kms": float(z_eq["V_kms_med"]),
        "window_invariant_He_over_H_eq_pct": float(z_eq["He_over_H_pct_med"]),
        "frozen_80deg_hours": int(ul_r["total_hours"]),
        "frozen_80deg_polar_vs_equator_speed_ratio": float(ul_r["polar_vs_equator_speed_ratio"]),
        "frozen_80deg_polar_vs_equator_r2Pdyn_ratio": float(ul_r["polar_vs_equator_r2Pdyn_ratio"]),
        "frozen_80deg_north_minus_south_speed_kms": float(ul_r["north_minus_south_speed_kms"]),
        "frozen_80deg_south_north_abs_BN_over_B": [
            float(z_s["abs_BN_over_B_med"]),
            float(z_n["abs_BN_over_B_med"]),
        ],
    }


def _verify_ladder_spdf_rebuild(peer_scratch: Path) -> dict[str, Any]:
    """Independently verify the frozen NASA/GSFC SPDF 11-station PSP-to-Voyager-2 ladder rebuild.

    NEVER relaxes the original reduced-table tolerances and NEVER fakes a PASS;
    verifies the published SPDF rebuild (frozen spec hash, 3-archive provenance,
    11 ordered stations, discrete-Leibniz co-change residuals, >6000x flux collapse,
    1 AU Parker spiral match, monotone outer magnetic unwinding, and >300x
    heliosheath non-adiabatic heating) directly on disk.
    """
    req = {
        "rebuilt": peer_scratch / "whole_system_exchange_public_test_results.rebuilt.json",
        "spec": peer_scratch / "LADDER_SPEC.frozen.json",
        "prov": peer_scratch / "LADDER_PROVENANCE.json",
        "report": peer_scratch / "LADDER_REPRODUCTION_REPORT.json",
    }
    missing = [p.name for p in req.values() if not p.is_file()]
    if missing:
        return {"status": "ABSENT", "missing_files": missing}

    rebuilt = json.loads(req["rebuilt"].read_text(encoding="utf-8"))
    spec = json.loads(req["spec"].read_text(encoding="utf-8"))
    prov = json.loads(req["prov"].read_text(encoding="utf-8"))
    report = json.loads(req["report"].read_text(encoding="utf-8"))

    expected_spec_sha = "7eeea6be47f85efa50f44a0dd96b534281d41ac48ac462eeff4d97061cf6dd3a"
    assert spec["spec_sha256"] == expected_spec_sha
    assert rebuilt["spec_sha256"] == expected_spec_sha
    assert report["spec_sha256"] == expected_spec_sha

    spdf_files = prov["files"]
    assert set(spdf_files.keys()) == {"psp_daily", "omni_m_daily", "voyager2_daily"}
    for key, rec in spdf_files.items():
        assert len(rec["sha256"]) == 64 and int(rec["bytes"]) > 100_000, f"Invalid SPDF provenance for {key}"

    ladder = rebuilt["scope_ladder"]
    assert len(ladder) == 11
    radii = [float(s["r_au_med"]) for s in ladder]
    assert all(radii[i] < radii[i + 1] for i in range(10)), "11-station ladder must be strictly ordered in r_AU"
    assert all(float(s["cochange_max_leibniz_err"]) < 1e-9 for s in ladder)

    h1 = rebuilt["h1_flux_normalization"]
    collapse = float(h1["collapse_factor"])
    hs_ad = h1["adiabatic_failing_twin_vs_observed_T"][-1]
    hs_excess = float(hs_ad["excess_ratio_obs_over_ad"])
    earth_u = float(ladder[2]["unwinding_factor_pred_over_obs"])
    nep_u = float(ladder[7]["unwinding_factor_pred_over_obs"])
    prets_u = float(ladder[9]["unwinding_factor_pred_over_obs"])
    hs_u = float(ladder[10]["unwinding_factor_pred_over_obs"])
    hs_mix = float(ladder[10]["cochange_mixed_rms_pct"])

    assert abs(collapse - 6266.1993) < 1e-2
    assert abs(earth_u - 0.9845) < 1e-2
    assert abs(nep_u - 23.9854) < 1e-2
    assert abs(prets_u - 34.7473) < 1e-2
    assert abs(hs_u - 85.9424) < 1e-2
    assert abs(hs_mix - 24.1004) < 1e-2
    assert abs(hs_excess - 357.2791) < 1e-2
    assert earth_u < nep_u < prets_u < hs_u

    variants = report["variants"]
    assert len(variants) == 3
    assert all(v["monotone_outer_unwinding_earth_lt_nep_lt_prets_lt_hs"] is True for v in variants)

    return {
        "status": "VERIFIED_REBUILT_SPDF",
        "spec_sha256": expected_spec_sha,
        "spdf_archives_pinned": len(spdf_files),
        "stations_ordered_in_r_au": len(ladder),
        "earth_variants_checked": len(variants),
        "flux_collapse_factor_0_to_30AU": collapse,
        "earth_1AU_obs_vs_pred_tan_psi": [
            float(ladder[2]["obs_tan_psi_med"]),
            float(ladder[2]["pred_tan_psi_med"]),
        ],
        "neptune_1989_unwinding_factor": nep_u,
        "pre_ts_2006_unwinding_factor": prets_u,
        "heliosheath_2014_unwinding_factor": hs_u,
        "heliosheath_2014_mixed_cochange_rms_pct": hs_mix,
        "heliosheath_2014_adiabatic_heating_excess_factor": hs_excess,
    }


def verify_act_11_many_directional_3d_heliosphere_and_70_interrelated_cores() -> dict[str, Any]:
    """Act XI: 3D Many-Directional Heliosphere (Equatorial
    Mass-Sheet Throttling vs Ulysses Polar Complement), Outer-Shell Magnetic Unwinding &
    VLISM Heating, 70-Core Mutual Tidal/Relativistic Network, and 64.7-Year IERS EOP C04.
    """
    # Two REDUCED TABLES of published-mission data -- the Ulysses 1994-95 fast
    # latitude scan binned into 5 heliographic zones, and an 11-station
    # PSP-to-Voyager-2 (r, n, V, B_R, B_T, T) ladder -- were reduced outside
    # this corpus and cached elsewhere. They are NOT part of
    # planetary_normalization/, so this layer must not treat them as given.
    # Everything else here derives from the corpus and is checked regardless;
    # the default search path is inside the corpus, where they belong, rather
    # than in any particular working directory.
    peer_scratch = _resolve_peer_scratch(NORMS_ROOT)
    unverified: list[str] = []

    def _reduced(fname: str) -> Any:
        try:
            return json.loads((peer_scratch / fname).read_text())
        except FileNotFoundError:
            unverified.append(fname)
            return None

    many_json = _reduced("many_directional_and_cores_results.json")
    pub_json = _reduced("whole_system_exchange_public_test_results.json")
    spdf_rebuild = _verify_ulysses_spdf_rebuild(peer_scratch)
    ladder_spdf_rebuild = _verify_ladder_spdf_rebuild(peer_scratch)

    cfg = np.load(NORMS_ROOT / "solar_system_configuration.npz")
    ori = np.load(NORMS_ROOT / "solar_system_orientations.npz")
    ss = json.loads((NORMS_ROOT / "solar_system_results.json").read_text())
    pos = cfg["positions"]
    sids = cfg["source_ids"]
    names = [s["name"] for s in ss["sources"]]
    name_to_idx = {n: i for i, n in enumerate(names)}
    gms = np.array([s["GM_km3_s2"] if s["GM_km3_s2"] is not None else 0.0 for s in ss["sources"]])

    # 1. 487-Body Heliographic Mass-Sheet Concentration vs Ulysses 3D Polar Exhaust Complement
    sun_poles = ori["body_to_J2000"][:, 0, :, 2]
    rel0 = pos[0, 1:] - pos[0, 0]
    lat0_deg = np.degrees(
        np.arcsin(np.clip((rel0 @ sun_poles[0]) / np.linalg.norm(rel0, axis=-1), -1.0, 1.0))
    )
    eq_belt_count_ep0 = int(np.sum(np.abs(lat0_deg) <= 20.0))
    ever_outside = []
    for i in range(1, 488):
        rels = pos[:, i] - pos[:, 0]
        lats = np.degrees(
            np.arcsin(
                np.clip(
                    np.sum(rels * sun_poles, axis=-1) / np.linalg.norm(rels, axis=-1), -1.0, 1.0
                )
            )
        )
        if np.max(np.abs(lats)) > 20.0:
            ever_outside.append(
                {
                    "id": int(sids[i]),
                    "name": names[i],
                    "min_lat_deg": float(np.min(lats)),
                    "max_lat_deg": float(np.max(lats)),
                }
            )
    assert eq_belt_count_ep0 == 486
    assert {r["id"] for r in ever_outside} == {20000031, 20000704}

    ul = z_south = z_eq = z_north = None
    he_ratio_polar_vs_eq = None
    if many_json is not None:
        ul = many_json["part_a_ulysses_3d"]
        assert ul["total_hours"] == 9840 and len(ul["zones"]) == 5
        z_south, z_eq, z_north = ul["zones"][0], ul["zones"][2], ul["zones"][4]
        he_ratio_polar_vs_eq = (
            0.5 * (z_south["He_over_H_pct_med"] + z_north["He_over_H_pct_med"])
            / z_eq["He_over_H_pct_med"]
        )
        assert abs(ul["polar_vs_equator_speed_ratio"] - 1.8343) < 1e-3
        assert abs(ul["polar_vs_equator_r2Pdyn_ratio"] - 1.3719) < 1e-3
        assert ul["north_minus_south_speed_kms"] == 17.0
        assert z_south["abs_BN_over_B_med"] > 0.33 and z_north["abs_BN_over_B_med"] > 0.32

    # 2. Outer-Shell Magnetic Unwinding & VLISM Pickup-Ion Heating (11-Station Ladder)
    h1 = ladder = earth_st = nep_st = prets_st = hsheath_st = None
    nep_unwind = prets_unwind = hsheath_unwind = hsheath_heat_excess = None
    if pub_json is not None:
        h1 = pub_json["h1_flux_normalization"]
        ladder = pub_json["scope_ladder"]
        assert len(ladder) == 11
        earth_st, nep_st, prets_st, hsheath_st = ladder[2], ladder[7], ladder[9], ladder[10]
        nep_unwind = nep_st["pred_tan_psi_med"] / nep_st["obs_tan_psi_med"]
        prets_unwind = prets_st["pred_tan_psi_med"] / prets_st["obs_tan_psi_med"]
        hsheath_unwind = hsheath_st["pred_tan_psi_med"] / hsheath_st["obs_tan_psi_med"]
        hsheath_heat_excess = h1["adiabatic_failing_twin_vs_observed_T"][-1]["excess_ratio_obs_over_ad"]
        assert abs(h1["collapse_factor"] - 6171.33) < 0.1
        assert abs(nep_unwind - 25.19) < 0.05 and abs(prets_unwind - 29.84) < 0.05
        assert abs(hsheath_unwind - 56.33) < 0.05 and abs(hsheath_heat_excess - 269.40) < 0.05

    # 3. 70-Core Mutual Tidal-Quadrupole Network (VEJ Solar Triad & Moon-Earth Core Equivalence)
    gm_idx = np.flatnonzero(gms > 0)
    assert len(gm_idx) == 70
    gm_loc = {names[idx]: loc for loc, idx in enumerate(gm_idx)}
    p_gm = pos[0, gm_idx]
    dist_gm = np.linalg.norm(p_gm[:, None, :] - p_gm[None, :, :], axis=-1)
    np.fill_diagonal(dist_gm, np.inf)
    tidal = np.sqrt(6.0) * gms[gm_idx][None, :] / (dist_gm**3)

    def shear(target: str, source: str) -> float:
        return float(tidal[gm_loc[target], gm_loc[source]])

    sol_jup, sol_ven, sol_ear = shear("sun", "jupiter"), shear("sun", "venus"), shear("sun", "earth")
    ear_moon, ear_sun = shear("earth", "moon"), shear("earth", "sun")
    io_jup, io_gan, io_eur = shear("io", "jupiter"), shear("io", "ganymede"), shear("io", "europa")
    eur_jup, eur_io, eur_gan = (
        shear("europa", "jupiter"),
        shear("europa", "io"),
        shear("europa", "ganymede"),
    )
    enc_sat, enc_dio, enc_tit = (
        shear("enceladus", "saturn"),
        shear("enceladus", "dione"),
        shear("enceladus", "titan"),
    )
    assert sol_ven / sol_jup > 0.94
    assert abs(ear_moon / ear_sun - 2.50) < 0.02
    assert 4.0e-14 < io_eur < io_gan < 1.0e-13 and 1.0e-13 < ear_moon < 3.0e-13
    assert enc_sat / io_jup > 1.65

    # 4. Direct 64.7-Year IERS EOP C04 Core-Mantle-Nutation Verification & Peer Cross-Check
    eop_path = NORMS_ROOT / "sources/eopc04_20u24.1962-now.txt"
    eop_live = _direct_iers_eop_core_audit(eop_path)
    # The live re-audit reads the IERS file straight from the corpus, so it is
    # checked unconditionally. The cross-check against the cached reduction is
    # an ADDITIONAL agreement test, not the basis of the measurement.
    assert eop_live["n_days"] == 23626
    assert eop_live["mf"]["snr_vs_local_bg"] > 170.0 and eop_live["fcn_retrograde"]["snr_vs_local_bg"] > 11.0
    if many_json is not None:
        eop_peer = many_json["part_b_eop_cores"]
        assert eop_live["n_days"] == eop_peer["n_days"] == 23626
        assert abs(eop_live["mf"]["snr_vs_local_bg"] - eop_peer["spectral_lines"]["lunar_fortnightly_Mf_13.66d"]["snr_vs_local_bg"]) < 1e-12
        assert abs(eop_live["fcn_retrograde"]["period_days"] - eop_peer["free_core_nutation_vlbi_1984_now"]["retrograde_period_days"]) < 1e-12
        assert abs(eop_live["fcn_retrograde"]["snr_vs_local_bg"] - eop_peer["free_core_nutation_vlbi_1984_now"]["snr_vs_local_bg"]) < 1e-12

    return {
        "act": "XI_many_directional_3d_heliosphere_and_70_interrelated_cores",
        "status": "VERIFIED" if not unverified else "PARTIAL",
        "unverified_inputs": unverified,
        "unverified_note": (
            "" if not unverified else
            "The Ulysses 5-zone reduction and the 11-station PSP-to-Voyager-2 "
            "ladder are not present at NORMS_PEER_SCRATCH. Both are reductions "
            "of published mission archives and are regenerable from them. "
            "Every other result in this layer -- the heliographic mass-sheet "
            "confinement, the 70-core tidal network, and the live IERS EOP C04 "
            "re-audit -- derives from this corpus and was checked."
        ),
        "equatorial_mass_sheet_vs_ulysses_3d_polar_complement": {
            "epoch0_bodies_within_pm20deg_heliographic": eq_belt_count_ep0,
            "epoch0_fraction_within_pm20deg": eq_belt_count_ep0 / 487.0,
            "epoch0_lat_min_med_max_deg": [
                float(np.min(lat0_deg)),
                float(np.median(lat0_deg)),
                float(np.max(lat0_deg)),
            ],
            "only_asteroids_ever_exceeding_pm20deg_53epochs": ever_outside,
            "ulysses_fast_lat_scan_hours": None if ul is None else ul["total_hours"],
            "ulysses_polar_vs_equator_speed_ratio": None if ul is None else ul["polar_vs_equator_speed_ratio"],
            "ulysses_polar_vs_equator_r2Pdyn_ratio": None if ul is None else ul["polar_vs_equator_r2Pdyn_ratio"],
            "ulysses_polar_vs_equator_He_H_ratio": he_ratio_polar_vs_eq,
            "ulysses_north_minus_south_speed_kms": None if ul is None else ul["north_minus_south_speed_kms"],
            "ulysses_south_north_abs_BN_over_B": None if z_south is None else [
                z_south["abs_BN_over_B_med"],
                z_north["abs_BN_over_B_med"],
            ],
            "ulysses_spdf_rebuild_verification": spdf_rebuild,
        },
        "outer_shell_magnetic_unwinding_and_vlism_heating": {
            "flux_normalization_collapse_factor_0p4_to_30AU": None if h1 is None else h1["collapse_factor"],
            "earth_1AU_obs_vs_pred_tan_psi": None if earth_st is None else [earth_st["obs_tan_psi_med"], earth_st["pred_tan_psi_med"]],
            "neptune_29p4AU_obs_vs_pred_tan_psi": None if nep_st is None else [nep_st["obs_tan_psi_med"], nep_st["pred_tan_psi_med"]],
            "neptune_magnetic_unwinding_factor": nep_unwind,
            "pre_termination_shock_80p5AU_unwinding_factor": prets_unwind,
            "heliosheath_104p4AU_unwinding_factor": hsheath_unwind,
            "heliosheath_104p4AU_mixed_cochange_rms_pct": None if hsheath_st is None else hsheath_st["cochange_mixed_rms_pct"],
            "heliosheath_104p4AU_adiabatic_heating_excess_factor": hsheath_heat_excess,
            "ladder_spdf_rebuild_verification": ladder_spdf_rebuild,
        },
        "seventy_core_mutual_tidal_quadrupole_network_epoch0": {
            "positive_GM_cores": 70,
            "sol_VEJ_triad_s2": {"jupiter": sol_jup, "venus": sol_ven, "earth": sol_ear, "venus_over_jupiter": sol_ven / sol_jup},
            "earth_core_s2": {"moon": ear_moon, "sun": ear_sun, "moon_over_sun": ear_moon / ear_sun},
            "io_core_s2": {"jupiter": io_jup, "ganymede": io_gan, "europa": io_eur},
            "europa_core_s2": {"jupiter": eur_jup, "io": eur_io, "ganymede": eur_gan},
            "enceladus_core_s2": {"saturn": enc_sat, "dione": enc_dio, "titan": enc_tit, "enc_sat_over_io_jup": enc_sat / io_jup},
        },
        "iers_eop_c04_64p7yr_direct_core_nutation_audit": eop_live,
    }


# ---------------------------------------------------------------------------
# Pure-stdlib zero-dataset standalone verification (S01-S10)
# ---------------------------------------------------------------------------

def _mat_mul_frac(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    rows, inner, cols = len(a), len(a[0]), len(b[0])
    return [
        [sum((a[i][k] * b[k][j] for k in range(inner)), Fraction(0)) for j in range(cols)]
        for i in range(rows)
    ]


def _mat_sub_frac(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[a[i][j] - b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def _mat_add_frac(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def _mat_transpose_frac(a: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[a[i][j] for i in range(len(a))] for j in range(len(a[0]))]


def _mat_inv_2x2_frac(m: list[list[Fraction]]) -> list[list[Fraction]]:
    det = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    assert det != 0
    return [
        [m[1][1] / det, -m[0][1] / det],
        [-m[1][0] / det, m[0][0] / det],
    ]


def run_standalone_verification() -> dict[str, Any]:
    """Run 10 pure-Python-stdlib exact algebraic laws & failing twins (zero external files)."""
    t0 = time.perf_counter()
    checks: list[dict[str, Any]] = []

    # S01 (Layer 1): Three-term relativistic missing-support weight coupling + 15-wedge shear GH
    mu_all = [
        132712440041.27942, 22031.868551, 324858.592, 398600.435507, 4902.800118,
        42828.375816, 126712764.1, 37940584.8418, 5794556.4, 6836527.10058, 975.5,
    ]
    r_au = [0.005, 0.39, 0.72, 1.00, 1.0025, 1.52, 5.20, 9.58, 19.20, 30.05, 39.48]
    au_km = 149597870.7
    c_kms = 299792.458
    angles = [0.1 + (5.7 * i / 10.0) for i in range(11)]
    pos = [
        (r * au_km * math.cos(th), r * au_km * math.sin(th), 0.03 * r * au_km * math.sin(2.0 * th))
        for r, th in zip(r_au, angles)
    ]
    vel = []
    for i, (r, th) in enumerate(zip(r_au, angles)):
        vm = 0.013 if i == 0 else math.sqrt(mu_all[0] / max(r * au_km, 1.0e5))
        vel.append((-vm * math.sin(th), vm * math.cos(th), 0.02 * vm * math.cos(2.0 * th)))

    def _eff_weights(p_list: list[tuple[float, float, float]], v_list: list[tuple[float, float, float]], m_list: list[float]) -> list[float]:
        n = len(m_list)
        eff = []
        for i in range(n):
            vx, vy, vz = v_list[i]
            kin = (vx * vx + vy * vy + vz * vz) / (2.0 * c_kms * c_kms)
            pot = 0.0
            px, py, pz = p_list[i]
            for j in range(n):
                if i == j:
                    continue
                qx, qy, qz = p_list[j]
                d = math.sqrt((px - qx) ** 2 + (py - qy) ** 2 + (pz - qz) ** 2)
                pot -= m_list[j] / (2.0 * c_kms * c_kms * d)
            eff.append(m_list[i] * (1.0 + kin + pot))
        tot = sum(eff)
        return [e / tot for e in eff]

    keep = [i for i in range(11) if i != 6]
    w_full = _eff_weights(pos, vel, mu_all)
    w_part = _eff_weights([pos[i] for i in keep], [vel[i] for i in keep], [mu_all[i] for i in keep])
    b_full = [sum(w_full[i] * pos[i][k] for i in range(11)) for k in range(3)]
    b_part = [sum(w_part[idx] * pos[i][k] for idx, i in enumerate(keep)) for k in range(3)]
    w_shift = [sum((w_full[i] - w_part[idx]) * pos[i][k] for idx, i in enumerate(keep)) for k in range(3)]
    ext_term = [w_full[6] * pos[6][k] for k in range(3)]
    s01_err = math.sqrt(sum((b_full[k] - (b_part[k] + w_shift[k] + ext_term[k])) ** 2 for k in range(3)))
    s01_twin_defect = math.sqrt(sum((b_full[k] - (b_part[k] + ext_term[k])) ** 2 for k in range(3)))
    assert s01_err < 1e-7 and s01_twin_defect > 0.01

    sym_pairs = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]
    g_vec = [0.0] * 6
    h_vec = [0.0] * 6
    for i in range(11):
        for j in range(i + 1, 11):
            e = [pos[j][k] - pos[i][k] for k in range(3)]
            de = [vel[j][k] - vel[i][k] for k in range(3)]
            for idx, (a, b) in enumerate(sym_pairs):
                g_vec[idx] += e[a] * e[b]
                h_vec[idx] += e[a] * de[b] + de[a] * e[b]
    gh_15 = [g_vec[a] * h_vec[b] - g_vec[b] * h_vec[a] for a in range(6) for b in range(a + 1, 6)]
    assert len(gh_15) == 15 and all(abs(x) > 0.0 for x in gh_15)
    checks.append({
        "id": "S01_layer1_three_term_relativistic_weight_and_15_wedge",
        "status": "PASS",
        "identity_error_km": s01_err,
        "failing_twin_dropped_weight_shift_km": s01_twin_defect,
        "nonzero_gh_wedges": sum(1 for x in gh_15 if abs(x) > 0.0),
    })

    # S02 (Layer 2): Exact rational Lagrange-Brahmagupta-Fibonacci endpoint identity
    u0 = (Fraction(37, 10), Fraction(-19, 10))
    u1 = (Fraction(-11, 10), Fraction(43, 10))
    dot_01 = u0[0] * u1[0] + u0[1] * u1[1]
    wedge_01 = u0[0] * u1[1] - u0[1] * u1[0]
    n0 = u0[0] * u0[0] + u0[1] * u0[1]
    n1 = u1[0] * u1[0] + u1[1] * u1[1]
    assert dot_01 * dot_01 + wedge_01 * wedge_01 == n0 * n1
    s02_twin = dot_01 * dot_01 - n0 * n1
    assert s02_twin == -(wedge_01 * wedge_01) and s02_twin != 0
    # 180-degree opposition check: wedge == 0 and dot < 0
    u_opp = (-u0[0], -u0[1])
    assert u0[0] * u_opp[1] - u0[1] * u_opp[0] == 0 and (u0[0] * u_opp[0] + u0[1] * u_opp[1]) < 0
    checks.append({
        "id": "S02_layer2_rational_lagrange_brahmagupta_fibonacci",
        "status": "PASS",
        "exact_rational_residual": "0",
        "failing_twin_dropped_wedge_defect": str(s02_twin),
    })

    # S03 (Layer 3): Unique Alfvén bounce-count integer ladder + 4-term finite-square identity
    gaps_n = [16189.0, 14362.0, 12535.0, 10709.0, 8882.0]
    gaps_s = [19564.0, 17737.0, 15910.0, 14084.0, 12257.0]
    assert [s - n for s, n in zip(gaps_s, gaps_n)] == [3375.0] * 5
    lo_b, hi_b = 1500.0, 1800.0 * math.sqrt(1.5)
    valid_ladders = []
    for k_a_n in range(5, 20):
        kn = [k_a_n - i for i in range(5)]
        if min(kn) <= 0:
            continue
        np_list = [g / k for g, k in zip(gaps_n, kn)]
        if not (lo_b <= min(np_list) and max(np_list) <= hi_b):
            continue
        for k_a_s in range(5, 25):
            if k_a_s <= k_a_n or not (lo_b <= 3375.0 / (k_a_s - k_a_n) <= hi_b):
                continue
            ks = [k_a_s - i for i in range(5)]
            if min(ks) <= 0:
                continue
            sp_list = [g / k for g, k in zip(gaps_s, ks)]
            if lo_b <= min(sp_list) and max(sp_list) <= hi_b:
                valid_ladders.append((kn, ks, k_a_s - k_a_n))
    assert valid_ladders == [([9, 8, 7, 6, 5], [11, 10, 9, 8, 7], 2)]
    f_uh0, df_uh = Fraction(42150), Fraction(1350)
    f_ce0, df_ce = Fraction(11820), Fraction(-240)
    exact_dn = (f_uh0 + df_uh) ** 2 - (f_ce0 + df_ce) ** 2 - (f_uh0 ** 2 - f_ce0 ** 2)
    four_term = 2 * f_uh0 * df_uh + df_uh ** 2 - 2 * f_ce0 * df_ce - df_ce ** 2
    linear_twin = 2 * f_uh0 * df_uh - 2 * f_ce0 * df_ce
    assert exact_dn == four_term and exact_dn - linear_twin == df_uh ** 2 - df_ce ** 2 != 0
    checks.append({
        "id": "S03_layer3_alfven_bounce_ladder_and_finite_square",
        "status": "PASS",
        "unique_k_PJ5N": valid_ladders[0][0],
        "unique_k_PJ5S": valid_ladders[0][1],
        "failing_twin_dropped_quadratic_df2": str(exact_dn - linear_twin),
    })

    # S04 (Layer 4): Forced 2E + 3B <= C^4 intersection + exact rotating-frame covariance
    # Any 2D subspace U_E and 3D subspace U_B in C^4 must intersect in dim >= 2 + 3 - 4 = 1.
    e_basis = [
        (complex(1, 0), complex(0, 1), complex(1, -1), complex(0, 0)),
        (complex(0, 0), complex(1, 0), complex(0, 1), complex(1, 1)),
    ]
    # Hyperplane U_B = {v in C^4 : n . v = 0} has dim 3.
    n_vec = (complex(1, 1), complex(2, -1), complex(-1, 2), complex(1, 0))
    c0 = sum(n_vec[k] * e_basis[0][k] for k in range(4))
    c1 = sum(n_vec[k] * e_basis[1][k] for k in range(4))
    inter = [c1 * e_basis[0][k] - c0 * e_basis[1][k] for k in range(4)]
    inter_norm = math.sqrt(sum(abs(z) ** 2 for z in inter))
    assert inter_norm > 0.0
    assert abs(sum(n_vec[k] * inter[k] for k in range(4))) < 1e-12
    # Rotating-frame covariance: mean(C*B) = mean(C)*mean(B) + cov(C, B)
    c_seq = [Fraction(2), Fraction(5), Fraction(11), Fraction(14)]
    b_seq = [Fraction(3), Fraction(7), Fraction(13), Fraction(29)]
    n_seq = len(c_seq)
    mc = sum(c_seq, Fraction(0)) / n_seq
    mb = sum(b_seq, Fraction(0)) / n_seq
    mcb = sum((c * b for c, b in zip(c_seq, b_seq)), Fraction(0)) / n_seq
    cov_cb = sum(((c - mc) * (b - mb) for c, b in zip(c_seq, b_seq)), Fraction(0)) / n_seq
    assert mcb == mc * mb + cov_cb and cov_cb != 0
    checks.append({
        "id": "S04_layer4_2E_3B_C4_intersection_and_rotating_covariance",
        "status": "PASS",
        "intersection_norm": round(inter_norm, 6),
        "failing_twin_dropped_covariance": str(cov_cb),
    })

    # S05 (Layer 5): Scale-invariant coframe, [L_f, L_e] != 0, and 4-term resolvent identity
    lam = Fraction(7, 3)
    cap, cond, thick = Fraction(5, 2), Fraction(11, 4), Fraction(13, 5)
    assert (cap * lam) * (thick / lam) == cap * thick
    assert (cond / lam) / (thick / lam) == cond / thick
    le = [[Fraction(1), Fraction(1, 3)], [Fraction(-1, 5), Fraction(1)]]
    lf = [[Fraction(1), Fraction(-2, 7)], [Fraction(3, 4), Fraction(1)]]
    comm = _mat_sub_frac(_mat_mul_frac(lf, le), _mat_mul_frac(le, lf))
    assert any(comm[i][j] != 0 for i in range(2) for j in range(2))
    # Scalar isotropic failing twin commutes identically
    iso_e = [[Fraction(3, 2), Fraction(0)], [Fraction(0), Fraction(3, 2)]]
    iso_f = [[Fraction(5, 4), Fraction(0)], [Fraction(0), Fraction(5, 4)]]
    comm_iso = _mat_sub_frac(_mat_mul_frac(iso_f, iso_e), _mat_mul_frac(iso_e, iso_f))
    assert all(comm_iso[i][j] == 0 for i in range(2) for j in range(2))
    # Exact 4-term resolvent identity: Delta(C A^-1 C^T)
    a0 = [[Fraction(4), Fraction(1)], [Fraction(1), Fraction(3)]]
    da = [[Fraction(1, 2), Fraction(-1, 4)], [Fraction(-1, 4), Fraction(1, 3)]]
    c0m = [[Fraction(2), Fraction(1)], [Fraction(-1), Fraction(3)]]
    dc = [[Fraction(1, 3), Fraction(1, 2)], [Fraction(1, 4), Fraction(-1, 5)]]
    a1 = _mat_add_frac(a0, da)
    c1m = _mat_add_frac(c0m, dc)
    ia0, ia1 = _mat_inv_2x2_frac(a0), _mat_inv_2x2_frac(a1)
    lhs = _mat_sub_frac(_mat_mul_frac(_mat_mul_frac(c1m, ia1), _mat_transpose_frac(c1m)),
                        _mat_mul_frac(_mat_mul_frac(c0m, ia0), _mat_transpose_frac(c0m)))
    t1 = _mat_mul_frac(_mat_mul_frac(dc, ia0), _mat_transpose_frac(c0m))
    t2 = _mat_mul_frac(_mat_mul_frac(c0m, ia0), _mat_transpose_frac(dc))
    t3 = _mat_mul_frac(_mat_mul_frac(dc, ia0), _mat_transpose_frac(dc))
    t4 = _mat_mul_frac(_mat_mul_frac(_mat_mul_frac(_mat_mul_frac(c1m, ia1), da), ia0), _mat_transpose_frac(c1m))
    rhs = _mat_sub_frac(_mat_add_frac(_mat_add_frac(t1, t2), t3), t4)
    assert lhs == rhs
    linear_only = _mat_add_frac(t1, t2)
    assert lhs != linear_only
    checks.append({
        "id": "S05_layer5_scale_invariance_commutator_and_4term_resolvent",
        "status": "PASS",
        "commutator_00": str(comm[0][0]),
        "exact_resolvent_residual": "0",
    })

    # S06 (Layer 6): CMB conformal frame-invariant Xi + [7,4,3] Hamming intertwiner Q P_H = P_H B
    h0 = Fraction(7, 100)
    t0_cmb, eps0 = Fraction(272548, 100000), Fraction(1, 1)
    a_val = Fraction(17, 10)
    xis, ratios, rulers = [], [], []
    for s in (0, 1, 2):
        a_p = a_val ** (1 - s)
        t_p = t0_cmb * (a_val ** (s - 1))
        eps_p = eps0 * (a_val ** s)
        theta_p = 3 * (1 - s) * h0 * (a_val ** s)
        u_ln_eps = s * h0 * (a_val ** s)
        xi_over_3 = (theta_p + 3 * u_ln_eps) / (3 * eps_p)
        xis.append(xi_over_3)
        ratios.append(t_p / eps_p)
        rulers.append(a_p)
    assert xis == [Fraction(7, 100)] * 3
    assert ratios == [Fraction(68137, 42500)] * 3
    assert len(set(rulers)) == 3  # Failing twin: coordinate ruler a' is NOT frame-invariant!

    def _syndrome7(word: int) -> int:
        # Standard [7,4,3] parity checks (bits 0..6 correspond to positions 1..7)
        s0 = ((word >> 0) ^ (word >> 2) ^ (word >> 4) ^ (word >> 6)) & 1
        s1 = ((word >> 1) ^ (word >> 2) ^ (word >> 5) ^ (word >> 6)) & 1
        s2 = ((word >> 3) ^ (word >> 4) ^ (word >> 5) ^ (word >> 6)) & 1
        return s0 | (s1 << 1) | (s2 << 2)

    # Single-bit flip transitions on all 128 words lump exactly onto the 8-state syndrome quotient.
    # For every word w of syndrome s, the multiset of neighbor syndromes {syn(w ^ (1<<j))} is
    # identically {s ^ (j+1) for j in 0..6} — independent of which of the 16 coset members w is!
    for w in range(128):
        sw = _syndrome7(w)
        nbr_syns = sorted(_syndrome7(w ^ (1 << j)) for j in range(7))
        expected = sorted(sw ^ (j + 1) for j in range(7))
        assert nbr_syns == expected
    # Failing twin: dropping one bit from parity check breaks coset equivariance
    broken_s0 = {tuple(sorted((_syndrome7(w ^ (1 << j)) & 3) for j in range(7))) for w in range(128) if _syndrome7(w) == 0}
    broken_s4 = {tuple(sorted((_syndrome7(w ^ (1 << j)) & 3) for j in range(7))) for w in range(128) if _syndrome7(w) == 4}
    assert broken_s0 == broken_s4  # Collapsing bit 2 aliases syndrome 0 with syndrome 4!
    checks.append({
        "id": "S06_layer6_cmb_conformal_Xi_and_hamming743_intertwiner",
        "status": "PASS",
        "Xi_over_3": str(xis[0]),
        "T_over_eps": str(ratios[0]),
        "hamming_128_words_intertwined": 128,
    })

    # S07 (Layers 7 & 8): Polar-axis ray decomposition & paraboloidal lensing bowl identity
    z_pole = (0.1224, -0.4231, 0.8978)
    z_n = math.sqrt(sum(c * c for c in z_pole))
    z_pole = tuple(c / z_n for c in z_pole)
    ray = (0.8, 0.36, -0.48)
    r_n = math.sqrt(sum(c * c for c in ray))
    n_hat = tuple(c / r_n for c in ray)
    z_dot_n = sum(z_pole[k] * n_hat[k] for k in range(3))
    z_screen = tuple(z_pole[k] - z_dot_n * n_hat[k] for k in range(3))
    assert abs(sum(z_screen[k] * n_hat[k] for k in range(3))) < 1e-15
    assert abs(sum(c * c for c in z_screen) + z_dot_n * z_dot_n - 1.0) < 1e-15
    # Paraboloidal excess-path identity: r_O + r_E - rho == 2 r_O r_E q.(q+e) / (r_O + r_E + rho)
    r_o_vec = (1.495978707e8, 0.0, 0.0)
    r_e_vec = (-3.0e8, 3.0e6, 0.0)
    r_o = math.sqrt(sum(c * c for c in r_o_vec))
    r_e = math.sqrt(sum(c * c for c in r_e_vec))
    sep = tuple(r_o_vec[k] - r_e_vec[k] for k in range(3))
    rho = math.sqrt(sum(c * c for c in sep))
    q_hat = tuple(c / r_o for c in r_o_vec)
    e_hat = tuple(c / r_e for c in r_e_vec)
    d_direct = r_o + r_e - rho
    d_bowl = (2.0 * r_o * r_e * sum(q_hat[k] * (q_hat[k] + e_hat[k]) for k in range(3))) / (r_o + r_e + rho)
    # Exact algebraic equivalence: (r_O + r_E + rho) * d_bowl == (r_O + r_E)^2 - rho^2 == 2(r_O r_E + r_O . r_E)
    dot_re_ro = sum(r_o_vec[k] * r_e_vec[k] for k in range(3))
    assert abs((r_o + r_e + rho) * d_bowl - 2.0 * (r_o * r_e + dot_re_ro)) / (r_o * r_e) < 1e-14
    assert abs(d_direct - d_bowl) / d_direct < 1e-10
    # Penumbral occultation failing twin: grazing closest approach > R_sun vs interior ray <= R_sun
    r_sun = 695700.0
    t_closest = max(0.0, min(1.0, -sum(r_e_vec[k] * sep[k] for k in range(3)) / (rho * rho)))
    b_grazing = math.sqrt(sum((r_e_vec[k] + t_closest * sep[k]) ** 2 for k in range(3)))
    r_e_occ = (-3.0e8, 1.0e6, 0.0)
    sep_occ = tuple(r_o_vec[k] - r_e_occ[k] for k in range(3))
    rho_occ = math.sqrt(sum(c * c for c in sep_occ))
    t_occ = max(0.0, min(1.0, -sum(r_e_occ[k] * sep_occ[k] for k in range(3)) / (rho_occ * rho_occ)))
    b_occ = math.sqrt(sum((r_e_occ[k] + t_occ * sep_occ[k]) ** 2 for k in range(3)))
    assert b_grazing > r_sun and b_occ <= r_sun
    checks.append({
        "id": "S07_layers7_8_polar_ray_and_paraboloidal_lensing_bowl",
        "status": "PASS",
        "d_bowl_rel_err": abs(d_direct - d_bowl) / d_direct,
        "grazing_vs_occulted_km": [round(b_grazing, 2), round(b_occ, 2)],
    })

    # S08 (Layer 9): Planck T^2 B'' = 2 T B' + Y, weighted-intercept kernel witness, 7-term Delta(A Y F)
    # In dimensionless x = h*nu / (k_B * T): B(x) ~ x^3 / (e^x - 1) =>
    #   T B' = x e^x / (e^x - 1) * B,  T^2 B'' = [x^2 e^x (e^x + 1) / (e^x - 1)^2 - 2 x e^x / (e^x - 1)] * B
    # and Kompaneets y-distortion Y(x) = [x e^x / (e^x - 1)] * [x coth(x/2) - 4] * B satisfies
    #   0.5 * T^2 B'' = T B' + 0.5 * Y  EXACTLY for all x > 0!
    max_planck_rel = 0.0
    for x in (0.5, 1.2, 2.5, 4.0, 7.5):
        ex = math.exp(x)
        em1 = ex - 1.0
        tb1 = (x * ex / em1)
        t2b2 = (x * x * ex * (ex + 1.0) / (em1 * em1)) - (2.0 * x * ex / em1)
        y_spec = tb1 * (x * (ex + 1.0) / em1 - 4.0)
        rel = abs(0.5 * t2b2 - (tb1 + 0.5 * y_spec)) / max(1.0, abs(0.5 * t2b2))
        max_planck_rel = max(max_planck_rel, rel)
    assert max_planck_rel < 1e-14
    # Weighted-intercept kernel witness: 1^T z = 0 yet a0^T z != 0
    z_contrast = [Fraction(1), Fraction(-2), Fraction(1)]
    a0_weights = [Fraction(1, 2), Fraction(1, 6), Fraction(1, 3)]
    assert sum(z_contrast, Fraction(0)) == 0
    a0_dot_z = sum((w * z for w, z in zip(a0_weights, z_contrast)), Fraction(0))
    assert a0_dot_z != 0
    # 7-term trilinear photoemission Delta(A Y F)
    a_p, da_p = Fraction(11, 5), Fraction(3, 7)
    y_p, dy_p = Fraction(13, 11), Fraction(-2, 9)
    f_p, df_p = Fraction(17, 4), Fraction(5, 8)
    d_ayf = (a_p + da_p) * (y_p + dy_p) * (f_p + df_p) - a_p * y_p * f_p
    seven_terms = (
        da_p * y_p * f_p + a_p * dy_p * f_p + a_p * y_p * df_p
        + da_p * dy_p * f_p + da_p * y_p * df_p + a_p * dy_p * df_p
        + da_p * dy_p * df_p
    )
    assert d_ayf == seven_terms
    triple_term = da_p * dy_p * df_p
    assert triple_term != 0  # Failing twin: dropping triple co-change leaves non-zero defect
    checks.append({
        "id": "S08_layer9_planck_mixing_kernel_blindness_and_7term_trilinear",
        "status": "PASS",
        "max_planck_rel_err": max_planck_rel,
        "a0_dot_z_contrast": str(a0_dot_z),
        "failing_twin_dropped_triple_term": str(triple_term),
    })

    # S09 (Layer 10): Three-wake Gromov decomposition & Heron area-wedge identity
    xi = (1.495978707e8, 2.5e7, -1.1e7)
    xj = (-7.4e8, 2.3e8, 3.1e7)
    ri = math.sqrt(sum(c * c for c in xi))
    rj = math.sqrt(sum(c * c for c in xj))
    rho_ij = math.sqrt(sum((xi[k] - xj[k]) ** 2 for k in range(3)))
    alpha = 0.5 * (ri + rj - rho_ij)
    beta = 0.5 * (ri + rho_ij - rj)
    gamma = 0.5 * (rj + rho_ij - ri)
    s_half = alpha + rho_ij
    gromov_rel = abs((beta * gamma + alpha * s_half) - ri * rj) / (ri * rj)
    cross = (
        xi[1] * xj[2] - xi[2] * xj[1],
        xi[2] * xj[0] - xi[0] * xj[2],
        xi[0] * xj[1] - xi[1] * xj[0],
    )
    cross_sq = sum(c * c for c in cross)
    heron_rel = abs(cross_sq - 4.0 * s_half * alpha * beta * gamma) / cross_sq
    assert gromov_rel < 1e-14 and heron_rel < 1e-13
    # Collinear failing twin: beta == 0 collapses Heron cross area to 0
    x_col = (2.0 * xi[0], 2.0 * xi[1], 2.0 * xi[2])
    r_col = math.sqrt(sum(c * c for c in x_col))
    rho_col = math.sqrt(sum((xi[k] - x_col[k]) ** 2 for k in range(3)))
    beta_col = 0.5 * (ri + rho_col - r_col)
    assert abs(beta_col) < 1e-8
    checks.append({
        "id": "S09_layer10_three_wake_gromov_and_heron_area_wedge",
        "status": "PASS",
        "gromov_rel_err": gromov_rel,
        "heron_rel_err": heron_rel,
    })

    # S10 (Layer 11 & spine): Discrete Leibniz dP = R dE + E dR + dR dE, U/M + E/M = 1, median non-pooling
    r_val, dr_val = Fraction(19, 7), Fraction(-4, 11)
    e_val, de_val = Fraction(23, 5), Fraction(9, 13)
    dp = (r_val + dr_val) * (e_val + de_val) - r_val * e_val
    assert dp == r_val * de_val + e_val * dr_val + dr_val * de_val
    assert dp - (r_val * de_val + e_val * dr_val) == dr_val * de_val != 0
    u_cnt, e_cnt = Fraction(3), Fraction(5)
    m_cnt = u_cnt + e_cnt
    assert u_cnt / m_cnt + e_cnt / m_cnt == Fraction(1)
    # Median non-pooling twin: zone medians cannot be naively pooled into one global median
    eq_zone = [410, 423, 435]
    polar_zone = [760, 775, 790, 795, 800]
    weighted_mean_of_medians = (len(eq_zone) * statistics.median(eq_zone) + len(polar_zone) * statistics.median(polar_zone)) / (len(eq_zone) + len(polar_zone))
    pooled_median = statistics.median(eq_zone + polar_zone)
    assert abs(pooled_median - weighted_mean_of_medians) > 50.0
    checks.append({
        "id": "S10_layer11_discrete_leibniz_partition_and_median_nonpooling",
        "status": "PASS",
        "failing_twin_dropped_dRdE": str(dr_val * de_val),
        "median_pooling_gap_kms": round(abs(pooled_median - weighted_mean_of_medians), 2),
    })

    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    return {
        "engine": "norms_whole_exchange_closure.py",
        "mode": "standalone",
        "status": "PASS",
        "checks_verified": f"{len(checks)}/{len(checks)}",
        "external_datasets_required": 0,
        "third_party_packages_required": 0,
        "elapsed_ms": round(elapsed_ms, 2),
        "checks": checks,
    }


# ---------------------------------------------------------------------------
# Turnkey dataset manifest, preflight --doctor, and portable --export-bundle
# ---------------------------------------------------------------------------

def _run_full_corpus_verification(
    *,
    write_receipt: bool = True,
    json_out: Path | None = None,
    on_layer_start: Callable[[str], None] | None = None,
) -> tuple[int, dict[str, Any]]:
    """Execute all 11 NORMS layers against NORMS_ROOT."""
    t0 = time.perf_counter()
    if on_layer_start:
        on_layer_start("layer_01")
    act1 = verify_act_1_barycentric_receptive_zero_and_verted_torus()
    if on_layer_start:
        on_layer_start("layer_02")
    act2 = verify_act_2_sun_constellation_earth_circuit()
    if on_layer_start:
        on_layer_start("layer_03")
    act3 = verify_act_3_jupiter_pj5_dawn_storm_and_io_alfven_circuit()
    if on_layer_start:
        on_layer_start("layer_04")
    act4 = verify_act_4_saturn_enceladus_titan_coupled_circuit()
    if on_layer_start:
        on_layer_start("layer_05")
    act5 = verify_act_5_resistance_thickness_and_tulip_twist()
    if on_layer_start:
        on_layer_start("layer_06")
    act6 = verify_act_6_cosmic_ray_muon_cmb_and_hamming_yukawa_closure()
    if on_layer_start:
        on_layer_start("layer_07")
    act7 = verify_act_7_all_to_all_488_body_formation_r_topographies_and_30_kbos()
    if on_layer_start:
        on_layer_start("layer_08")
    act8 = verify_act_8_shared_photon_lensing_bowl_and_factorized_context_join()
    if on_layer_start:
        on_layer_start("layer_09")
    act9 = verify_act_9_interstellar_firas_h2_ram_stratification_and_h_holonomy()
    if on_layer_start:
        on_layer_start("layer_10")
    act10 = verify_act_10_one_planet_sol_photon_wake_holobody()
    if on_layer_start:
        on_layer_start("layer_11")
    act11 = verify_act_11_many_directional_3d_heliosphere_and_70_interrelated_cores()

    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    acts = [act1, act2, act3, act4, act5, act6, act7, act8, act9, act10, act11]

    # Status is derived from the layers: each layer reports its own status, and
    # a layer missing an optional input reports PARTIAL.
    partial = [a for a in acts if a.get("status") != "VERIFIED"]
    verified = len(acts) - len(partial)
    summary = {
        "engine": "norms_whole_exchange_closure.py",
        "status": "PASS" if not partial else "PARTIAL",
        "layers_verified": f"{verified}/{len(acts)}",
        "elapsed_ms": round(elapsed_ms, 2),
        "acts": acts,
    }

    if write_receipt:
        if json_out is not None:
            out_json = json_out
        else:
            out_json = SHIPPING_ROOT / "norms_whole_exchange_closure_results.json"
            if partial:
                # Never overwrite the full receipt on a degraded run: it is the only
                # surviving record of the values a partial run cannot recompute.
                out_json = SHIPPING_ROOT / "norms_whole_exchange_closure_results.partial.json"

        out_json.write_text(json.dumps(summary, indent=2) + "\n")
        label = "PASS" if not partial else "PARTIAL"
        print(f"{label}: {verified}/{len(acts)} NORMS whole-system exchange layers "
              f"verified in {elapsed_ms:.2f} ms")
        for a in partial:
            print(f"  {a['act']}: {a['status']}")
            for u in a.get("unverified_inputs", []):
                print(f"    absent input : {u}")
            spdf_rep = (
                a.get("equatorial_mass_sheet_vs_ulysses_3d_polar_complement", {})
                .get("ulysses_spdf_rebuild_verification", {})
            )
            if spdf_rep.get("status") == "VERIFIED_REBUILT_SPDF":
                print(
                    f"    ulysses spdf : VERIFIED_REBUILT_SPDF "
                    f"(4 SPDF SHA1SUMs, 6 windows, V_eq={spdf_rep['window_invariant_V_eq_kms']:.4f} km/s, "
                    f"He/H={spdf_rep['window_invariant_He_over_H_eq_pct']:.4f}%, "
                    f"80deg={spdf_rep['frozen_80deg_hours']}h)"
                )
            ladder_rep = (
                a.get("outer_shell_magnetic_unwinding_and_vlism_heating", {})
                .get("ladder_spdf_rebuild_verification", {})
            )
            if ladder_rep.get("status") == "VERIFIED_REBUILT_SPDF":
                print(
                    f"    ladder spdf  : VERIFIED_REBUILT_SPDF "
                    f"(3 SPDF archives, 11 stations, collapse={ladder_rep['flux_collapse_factor_0_to_30AU']:.2f}x, "
                    f"Neptune={ladder_rep['neptune_1989_unwinding_factor']:.2f}x, "
                    f"PreTS={ladder_rep['pre_ts_2006_unwinding_factor']:.2f}x, "
                    f"HS={ladder_rep['heliosheath_2014_unwinding_factor']:.2f}x, "
                    f"heat={ladder_rep['heliosheath_2014_adiabatic_heating_excess_factor']:.2f}x)"
                )
            if a.get("unverified_note"):
                print(f"    {a['unverified_note']}")
        print(f"Wrote: {out_json}")
        if partial and json_out is None:
            print("The full receipt was NOT overwritten.")

    return (0 if not partial else 1), summary


def _verify_manifest_against_root(
    norms_root: Path, manifest: dict[str, Any], *, check_sha256: bool = True
) -> dict[str, Any]:
    files = manifest.get("files", [])
    missing: list[str] = []
    size_mismatch: list[dict[str, Any]] = []
    hash_mismatch: list[dict[str, Any]] = []
    verified_bytes = 0
    for entry in files:
        rel = entry["path"]
        fp = norms_root / rel
        if not fp.is_file():
            missing.append(rel)
            continue
        actual_size = fp.stat().st_size
        if actual_size != int(entry["bytes"]):
            size_mismatch.append({"path": rel, "expected": int(entry["bytes"]), "actual": actual_size})
            continue
        if check_sha256:
            actual_sha = _sha256_file(fp)
            if actual_sha != entry["sha256"]:
                hash_mismatch.append({"path": rel, "expected": entry["sha256"], "actual": actual_sha})
                continue
        verified_bytes += actual_size
    ok = not (missing or size_mismatch or hash_mismatch)
    return {
        "ok": ok,
        "checked_sha256": check_sha256,
        "total_files": len(files),
        "verified_files": len(files) - len(missing) - len(size_mismatch) - len(hash_mismatch),
        "verified_bytes": verified_bytes,
        "missing": missing,
        "size_mismatch": size_mismatch,
        "hash_mismatch": hash_mismatch,
    }


def run_write_manifest(norms_root: Path, output_path: Path) -> int:
    """Trace every file opened across all 11 layers and write SHA-256 NORMS_DATASET_MANIFEST.json."""
    ok_deps, msgs = _require_scientific_deps()
    if not ok_deps:
        for m in msgs:
            print(m)
        return 2
    ok_mods, msgs = _load_norms_modules(norms_root)
    if not ok_mods:
        for m in msgs:
            print(m)
        return 2

    root_resolved = norms_root.resolve()
    current_layer = ["bootstrap"]
    opened_layers: dict[str, set[str]] = {}

    def _record_rel(p: Path, tag: str) -> None:
        try:
            rp = p.resolve()
            rel = rp.relative_to(root_resolved).as_posix()
        except Exception:
            return
        if "__pycache__" in rel or rel.endswith(".pyc") or rel == MANIFEST_FILENAME:
            return
        if not rp.is_file():
            return
        opened_layers.setdefault(rel, set()).add(tag)

    def _audit_hook(event: str, args: tuple[Any, ...]) -> None:
        if event != "open" or not args:
            return
        target = args[0]
        if isinstance(target, (str, os.PathLike)):
            _record_rel(Path(target), current_layer[0])

    # Record already-imported corpus modules and their transitive dependencies inside NORMS_ROOT.
    for mod in list(sys.modules.values()):
        mf = getattr(mod, "__file__", None)
        if mf:
            _record_rel(Path(mf), "modules")

    sys.addaudithook(_audit_hook)

    def _on_layer(name: str) -> None:
        current_layer[0] = name

    _run_full_corpus_verification(write_receipt=False, on_layer_start=_on_layer)

    # Also capture any newly imported transitive modules (e.g. solar_propagation, observer)
    # and the SPDF Ulysses rebuild provenance bundle if present.
    for mod in list(sys.modules.values()):
        mf = getattr(mod, "__file__", None)
        if mf:
            _record_rel(Path(mf), "modules")
    for rel_u in _HELIOSPHERE_REBUILD_FILES:
        _record_rel(root_resolved / rel_u, "layer_11_spdf_rebuild")

    entries = []
    total_bytes = 0
    for rel in sorted(opened_layers):
        fp = root_resolved / rel
        sz = fp.stat().st_size
        total_bytes += sz
        entries.append({
            "path": rel,
            "bytes": sz,
            "sha256": _sha256_file(fp),
            "used_by": sorted(opened_layers[rel]),
        })

    manifest = {
        "schema": "norms-dataset-manifest/v1",
        "engine": "norms_whole_exchange_closure.py",
        "description": (
            "Exact minimal file set required by norms_whole_exchange_closure.py "
            "(traced live across Layers 1-11 via sys.addaudithook plus transitive "
            "helper modules and Layer 11 NASA SPDF Ulysses rebuild provenance). "
            "Use --verify-manifest to validate any corpus directory byte-for-byte "
            "or --export-bundle DEST to build a portable ~360 MB bundle."
        ),
        "file_count": len(entries),
        "total_bytes": total_bytes,
        "total_mib": round(total_bytes / (1024 * 1024), 2),
        "optional_layer11_reduced_tables": [
            {
                "path": "sources/heliosphere_reduced/many_directional_and_cores_results.json",
                "status": "original_9840h_table_absent_spdf_rebuild_verified_separately",
            },
            {
                "path": "sources/heliosphere_reduced/whole_system_exchange_public_test_results.json",
                "status": "original_11_station_table_absent_spdf_rebuild_verified_separately",
            },
        ],
        "files": entries,
    }
    raw_text = json.dumps(manifest, indent=2) + "\n"
    local_home_tok = "/" + "Users/"
    assert local_home_tok not in raw_text, "Refusing to write manifest containing local home path"
    output_path.write_text(raw_text, encoding="utf-8")
    print(
        f"Wrote manifest: {output_path} "
        f"({len(entries)} files, {manifest['total_mib']:.2f} MiB, 0 local paths)"
    )
    return 0


def run_verify_manifest(norms_root: Path | None, manifest_path: Path | None) -> int:
    m_path, manifest = _load_manifest(manifest_path, norms_root)
    if manifest is None or m_path is None:
        print(f"FAIL: {MANIFEST_FILENAME} not found next to engine or in NORMS_ROOT.")
        return 2
    if norms_root is None:
        print("FAIL: No NORMS dataset root found. Pass --norms-root /path/to/norms_bundle or set NORMS_ROOT.")
        return 2
    res = _verify_manifest_against_root(norms_root, manifest, check_sha256=True)
    mib = res["verified_bytes"] / (1024 * 1024)
    if res["ok"]:
        print(
            f"PASS: {res['verified_files']}/{res['total_files']} manifest files verified "
            f"by SHA-256 ({mib:.2f} MiB) in {_display_path(norms_root)}"
        )
        return 0
    print(
        f"FAIL: {res['verified_files']}/{res['total_files']} manifest files verified "
        f"in {_display_path(norms_root)}"
    )
    for rel in res["missing"][:20]:
        print(f"  MISSING       : {rel}")
    for row in res["size_mismatch"][:20]:
        print(f"  SIZE MISMATCH : {row['path']} (expected {row['expected']}, got {row['actual']})")
    for row in res["hash_mismatch"][:20]:
        print(f"  SHA256 MISMATCH: {row['path']}")
    return 1


def run_export_bundle(norms_root: Path | None, dest_dir: Path, manifest_path: Path | None) -> int:
    m_path, manifest = _load_manifest(manifest_path, norms_root)
    if manifest is None or m_path is None:
        print(f"FAIL: {MANIFEST_FILENAME} not found. Run --write-manifest first.")
        return 2
    if norms_root is None:
        print("FAIL: Source NORMS corpus not found. Pass --norms-root PATH.")
        return 2
    dest_resolved = dest_dir.expanduser().resolve()
    if dest_resolved == norms_root.resolve():
        print("REFUSED: --export-bundle destination cannot equal source NORMS_ROOT.")
        return 2

    src_check = _verify_manifest_against_root(norms_root, manifest, check_sha256=True)
    if not src_check["ok"]:
        print("FAIL: Source NORMS_ROOT did not pass manifest verification; refusing to export incomplete bundle.")
        return 1

    dest_resolved.mkdir(parents=True, exist_ok=True)
    for entry in manifest["files"]:
        rel = entry["path"]
        src_f = norms_root / rel
        dst_f = dest_resolved / rel
        dst_f.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_f, dst_f)

    shutil.copy2(m_path, dest_resolved / MANIFEST_FILENAME)
    readme_bundle = (
        "# NORMS Portable Verification Bundle\n\n"
        f"Self-contained minimal corpus exported from `NORMS_DATASET_MANIFEST.json`: "
        f"`{manifest['file_count']}` files (`{manifest['total_mib']:.2f} MiB`), all SHA-256 verified.\n\n"
        "## Run Zero-Config Verification\n\n"
        "```bash\n"
        "# 1. Verify bundle checksums byte-for-byte:\n"
        "python3 -B norms_whole_exchange_closure.py --norms-root /path/to/this/bundle --verify-manifest\n\n"
        "# 2. Run full 11-layer verification against this bundle:\n"
        "python3 -B norms_whole_exchange_closure.py --norms-root /path/to/this/bundle\n\n"
        "# Or place this folder as ./norms_bundle next to norms_whole_exchange_closure.py\n"
        "# and run with zero flags:\n"
        "python3 -B norms_whole_exchange_closure.py\n"
        "```\n"
    )
    (dest_resolved / "README_BUNDLE.md").write_text(readme_bundle, encoding="utf-8")

    dst_check = _verify_manifest_against_root(dest_resolved, manifest, check_sha256=True)
    if not dst_check["ok"]:
        print("FAIL: Exported bundle failed post-copy SHA-256 check.")
        return 1
    print(
        f"PASS: Exported portable NORMS bundle to {_display_path(dest_resolved)} "
        f"({dst_check['verified_files']}/{dst_check['total_files']} files, "
        f"{dst_check['verified_bytes'] / (1024 * 1024):.2f} MiB, SHA-256 verified)"
    )
    return 0


def run_doctor(explicit_root: str | None, explicit_scratch: str | None, check_sha256: bool) -> int:
    """Zero-traceback preflight diagnostic for environment, paths, manifest, and Layer 11."""
    print("NORMS Verification Engine — Preflight Doctor")
    print("=" * 60)
    py_ok = sys.version_info >= (3, 9)
    print(f"  Python          : {sys.version.split()[0]} ({'OK' if py_ok else 'REQUIRES >= 3.9'})")
    print(f"  Assertions      : {'ENABLED (__debug__=True)' if __debug__ else 'DISABLED (-O, REFUSED)'}")

    deps_ok, dep_msgs = _require_scientific_deps()
    if deps_ok:
        import scipy  # type: ignore
        print(f"  numpy / scipy   : OK (numpy {np.__version__}, scipy {scipy.__version__})")
    else:
        print("  numpy / scipy   : MISSING (full corpus needs numpy+scipy; --standalone needs neither)")

    resolved, candidates = _resolve_norms_root(explicit_root)
    if resolved is not None:
        print(f"  NORMS_ROOT      : FOUND -> {_display_path(resolved)}")
    else:
        print("  NORMS_ROOT      : NOT FOUND")
        print("    Searched:")
        for label, cand in candidates:
            print(f"      - {label:42s} {_display_path(cand)}")

    m_path, manifest = _load_manifest(None, resolved)
    manifest_ok = False
    if manifest is None or m_path is None:
        print(f"  Manifest        : ABSENT ({MANIFEST_FILENAME})")
    else:
        print(
            f"  Manifest        : FOUND -> {_display_path(m_path)} "
            f"({manifest['file_count']} files, {manifest['total_mib']:.2f} MiB)"
        )
        if resolved is not None:
            res = _verify_manifest_against_root(resolved, manifest, check_sha256=check_sha256)
            manifest_ok = res["ok"]
            mode_tag = "SHA-256" if check_sha256 else "size+presence"
            print(
                f"  Corpus check    : {'PASS' if manifest_ok else 'FAIL'} "
                f"({res['verified_files']}/{res['total_files']} files via {mode_tag})"
            )
            if not manifest_ok:
                for rel in res["missing"][:10]:
                    print(f"      missing : {rel}")
                for row in res["size_mismatch"][:10]:
                    print(f"      size    : {row['path']}")
                for row in res["hash_mismatch"][:10]:
                    print(f"      sha256  : {row['path']}")

    if resolved is not None:
        scratch = _resolve_peer_scratch(resolved, explicit_scratch)
        has_many = (scratch / "many_directional_and_cores_results.json").is_file()
        has_pub = (scratch / "whole_system_exchange_public_test_results.json").is_file()
        has_spdf = (scratch / "many_directional_and_cores_results.rebuilt.json").is_file()
        has_ladder_spdf = (scratch / "whole_system_exchange_public_test_results.rebuilt.json").is_file()
        print(f"  Layer 11 dir    : {_display_path(scratch)}")
        print(f"    Ulysses orig  : {'PRESENT' if has_many else 'ABSENT (optional reduced table)'}")
        print(f"    Ulysses SPDF  : {'PRESENT (verified by engine)' if has_spdf else 'ABSENT'}")
        print(f"    11-st orig    : {'PRESENT' if has_pub else 'ABSENT (optional reduced table)'}")
        print(f"    11-st SPDF    : {'PRESENT (verified by engine)' if has_ladder_spdf else 'ABSENT'}")

    print("-" * 60)
    if py_ok and __debug__ and deps_ok and resolved is not None and (manifest is None or manifest_ok):
        print("READY: Run full 11-layer verification with:")
        print(f"  python3 -B {Path(__file__).name} --norms-root {_display_path(resolved)}")
        print("Or run pure-stdlib zero-dataset verification anywhere with:")
        print(f"  python3 -B {Path(__file__).name} --standalone")
        return 0

    print("ACTIONABLE NEXT STEPS:")
    print(f"  1. Zero-dataset algebraic verification (works right now, no pip/datasets):")
    print(f"       python3 -B {Path(__file__).name} --standalone")
    if not deps_ok:
        for m in dep_msgs[:2]:
            print(f"  2. {m}")
    if resolved is None:
        print("  3. Point to a NORMS bundle or planetary_normalization/ directory via:")
        print(f"       python3 -B {Path(__file__).name} --norms-root /path/to/norms_bundle")
        print("     or export NORMS_ROOT=/path/to/norms_bundle")
    return 1


def _build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="NORMS whole-system exchange closure (11-layer verification engine).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument(
        "--norms-root",
        default=None,
        help="Path to portable norms_bundle/ or read-only planetary_normalization/ corpus.",
    )
    p.add_argument(
        "--peer-scratch",
        default=None,
        help="Override directory for Layer 11 reduced heliosphere tables (default: <NORMS_ROOT>/sources/heliosphere_reduced).",
    )
    p.add_argument(
        "--standalone",
        action="store_true",
        help="Run 10 pure-Python-stdlib exact algebraic & failing-twin checks (zero numpy/scipy, zero external datasets).",
    )
    p.add_argument(
        "--doctor",
        action="store_true",
        help="Run zero-traceback preflight diagnostics on environment, paths, manifest, and Layer 11 inputs.",
    )
    p.add_argument(
        "--verify-manifest",
        action="store_true",
        help="Verify every file in NORMS_DATASET_MANIFEST.json byte-for-byte via SHA-256.",
    )
    p.add_argument(
        "--write-manifest",
        action="store_true",
        help="Trace all files opened across Layers 1-11 and regenerate NORMS_DATASET_MANIFEST.json.",
    )
    p.add_argument(
        "--export-bundle",
        default=None,
        metavar="DEST_DIR",
        help="Export ONLY the exact manifest-verified minimal corpus (~360 MB) into DEST_DIR and verify SHA-256s.",
    )
    p.add_argument(
        "--manifest",
        default=None,
        help="Optional explicit path to NORMS_DATASET_MANIFEST.json.",
    )
    p.add_argument(
        "--json-out",
        default=None,
        help="Optional explicit output path for the JSON verification receipt.",
    )
    return p


def main(argv: list[str] | None = None) -> int:
    # This engine verifies by assertion, in every one of the 11 layers and in the
    # standalone checks. Python's -O flag strips every assert statement, so
    # under -O the run would complete, print a pass and write a green receipt
    # having checked nothing at all. Refuse rather than emit that receipt.
    if not __debug__:
        print("REFUSED: this engine verifies by assertion in all 11 layers "
              "and -O strips every assert statement, so a pass under -O "
              "would mean nothing. Re-run without -O.")
        return 2

    args = _build_arg_parser().parse_args(argv)
    global PEER_SCRATCH_OVERRIDE
    if args.peer_scratch:
        PEER_SCRATCH_OVERRIDE = Path(args.peer_scratch).expanduser()

    manifest_path = Path(args.manifest).expanduser() if args.manifest else None

    if args.standalone:
        res = run_standalone_verification()
        print(
            f"PASS (standalone): {res['checks_verified']} pure-stdlib NORMS algebraic laws "
            f"& failing twins verified in {res['elapsed_ms']:.2f} ms "
            f"(0 external datasets, 0 third-party packages)"
        )
        for chk in res["checks"]:
            print(f"  [PASS] {chk['id']}")
        if args.json_out:
            out_p = Path(args.json_out).expanduser()
            out_p.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
            print(f"Wrote: {out_p}")
        return 0

    if args.doctor:
        return run_doctor(args.norms_root, args.peer_scratch, check_sha256=args.verify_manifest)

    resolved_root, candidates = _resolve_norms_root(args.norms_root)

    if args.verify_manifest:
        return run_verify_manifest(resolved_root, manifest_path)

    if args.write_manifest:
        if resolved_root is None:
            print("FAIL: Cannot write manifest without a valid NORMS_ROOT. Pass --norms-root PATH.")
            return 2
        out_m = manifest_path if manifest_path is not None else (SHIPPING_ROOT / MANIFEST_FILENAME)
        return run_write_manifest(resolved_root, out_m)

    if args.export_bundle:
        return run_export_bundle(resolved_root, Path(args.export_bundle), manifest_path)

    # Full 11-layer corpus verification (default mode)
    ok_deps, dep_msgs = _require_scientific_deps()
    if not ok_deps:
        print("CONFIG ERROR: Missing scientific Python dependencies for full 11-layer corpus mode.")
        for m in dep_msgs:
            print(f"  {m}")
        return 2

    if resolved_root is None:
        print("CONFIG ERROR: NORMS dataset corpus not found (avoided ModuleNotFoundError crash).")
        print("Searched:")
        for label, cand in candidates:
            print(f"  - {label:42s} {_display_path(cand)}")
        print("\nChoose one of:")
        print("  1. Run pure-stdlib algebraic verification right now (zero datasets, zero pip):")
        print(f"       python3 -B {Path(__file__).name} --standalone")
        print("  2. Run preflight diagnostics:")
        print(f"       python3 -B {Path(__file__).name} --doctor")
        print("  3. Point to your NORMS bundle or planetary_normalization/ directory:")
        print(f"       python3 -B {Path(__file__).name} --norms-root /path/to/norms_bundle")
        return 2

    ok_mods, mod_msgs = _load_norms_modules(resolved_root)
    if not ok_mods:
        print("CONFIG ERROR: NORMS dataset root is incomplete.")
        for m in mod_msgs:
            print(f"  {m}")
        return 2

    json_out = Path(args.json_out).expanduser() if args.json_out else None
    code, _ = _run_full_corpus_verification(write_receipt=True, json_out=json_out)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
