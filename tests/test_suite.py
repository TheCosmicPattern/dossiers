#!/usr/bin/env python3
"""Standard-Library `unittest` Discovery Suite for `TheCosmicPattern/dossiers`.

Allows any developer, researcher, or CI runner to execute:
    python3 -m unittest discover -s tests -v
with zero external packages installed.
"""
from __future__ import annotations

from fractions import Fraction
from pathlib import Path
import subprocess
import sys
import unittest
from xml.etree import ElementTree as ET

sys.dont_write_bytecode = True

TESTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = TESTS_DIR.parent
if str(REPO_ROOT / "demonstrators") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "demonstrators"))
if str(REPO_ROOT / "benchmarks") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "benchmarks"))
if str(REPO_ROOT / "methodologies") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "methodologies"))


class TestCosmicPatternCore(unittest.TestCase):
    """Fast deterministic unit tests covering de-centered theorems, BBP/FD MRI, & benchmarks."""

    def test_decentered_dual_planes_and_orbit_character(self) -> None:
        import spectral_deconvolution_and_secded_stream as spec

        res = spec.verify_decentered_dual_planes_character_and_cycle_spectrum()
        self.assertEqual(res["dual_fano_common_words"], [0, 127])
        self.assertEqual(res["affine_42_preserving_vs_exchanging"], (21, 21))
        self.assertEqual(res["simplicial_betti_over_f2_f3_f5_f7"], (1, 8, 0))
        self.assertGreater(int(res["composite_terminal_kernel_corrections"]), 0)  # type: ignore[arg-type]

    def test_seven_port_conservation_arbitrage_and_port_uniformity(self) -> None:
        import sensor_calibration_permutation_tomography as cal

        res = cal.verify_seven_port_conservation_arbitrage_and_port_uniformity()
        self.assertEqual(res["arbitrage_invariant_lost_gained"], (77, 140, 168))
        self.assertEqual(res["balanced_sufficient_9_families"], 1232)
        self.assertEqual(res["uniform_reading_frequency_of_1232"], 792)

    def test_cumulant_inclusion_chirality_and_mobius_regimes(self) -> None:
        import projective_mobius_tropical_and_cyclic_fixpoint as proj
        import sensor_calibration_permutation_tomography as cal

        inc = cal.verify_carrier_free_inclusion_and_signed_cumulant_flags()
        self.assertEqual(inc["general_r4_n5_to_10_dims"], [0, 0, 0, 14, 42, 90])
        self.assertEqual(inc["catalan_n2r_dims"], [1, 2, 5, 14])
        self.assertTrue(inc["n_tile_period6_seam_4_to_200"])
        self.assertTrue(inc["two_level_noncollapse_4_to_200"])
        self.assertEqual(inc["delayed_rounding_n8_var_k2"], [520852.0, 0.0, -520852.0])
        self.assertEqual(inc["delayed_rounding_n15_var_k2"], [-1.0, 0.0, 1.0])
        self.assertTrue(inc["signed_flag_nonsymmetric"])
        self.assertTrue(inc["signed_105_to_14_reconstructed"])

        mob = proj.verify_projective_cumulant_nonsymmetry_and_inversion()
        self.assertEqual(mob["rational_mirror_inversion_v_pair"], ["-1251/20", "11377341/15680"])
        self.assertEqual(mob["mirror_v2_ratio_bounds_over_B3"], ["1/4802", "15/4802"])
        self.assertEqual(mob["nonsym_row30_slope_v_prime_0"], 4741632)
        self.assertTrue(mob["skew_odd_pole_reversed_all_435_gaps"])

    def test_rectangular_bbp_spike_and_dual_plane_fd_sieve(self) -> None:
        import spiked_casorati_svd_and_fd_epoch_sieve as mri

        r1 = mri.verify_exact_rational_bbp_inversion_and_aspect_bias()
        self.assertEqual(r1["canonical_16x9_theta4_witness"], {"y_sq": 50, "theta_sq": 16, "eta_gd_sq": "49/50"})
        r3 = mri.verify_firmm_fd_dual_plane_sieve_and_drift_trap()
        self.assertTrue(r3["reciprocal_plane_b_closures_captured"])
        self.assertEqual(r3["subthreshold_019_drift_thr_good_vs_calm_epochs"], (60, 0))

    def test_prime_constants_dedekind_splitting_and_euler_peeling(self) -> None:
        import prime_constants_lenses_and_ideal_splitting as pcl

        res = pcl.verify_all_prime_constants_and_lenses()
        self.assertEqual(res["status"], "PASS")
        self.assertEqual(res["dedekind_1878_cubic_p2"]["kummer_valuations_of_2"], [1, 1, 1])
        self.assertEqual(res["smooth_monoid_positions_142857_999999"], [278, 477])
        self.assertEqual(res["euler_mass_peeling_subsets_verified"], 256)
        self.assertEqual(res["p17_primitive_roots_antipodal"], [3, 5, 6, 7, 10, 11, 12, 14])

    def test_collatz_structural_determination_and_hamming_instrument(self) -> None:
        import collatz_seam_carry_and_horizon_bit as col
        import presentation_deck_hamming_instrument as deck

        sec6 = col.verify_section6_structural_determination_and_falsification()
        self.assertEqual(sec6["law10_fault_split_j5_27_vs_neg5"], [[3, 0, 2], [3, 1, 1]])
        self.assertEqual(sec6["three_x_plus_5_failures_13_and_descending_tails_7"], [13, 7])
        self.assertEqual(sec6["first_47_run_candidate"], [1, 217976794617, 137528045312])
        self.assertEqual(sec6["denjoy_koksma_settled_negative_cycle_length"], 10444046)
        deck.check_sum_xor_and_bridge()
        deck.check_periodic_tiling()
        deck.check_fano_trichotomy()

    def test_quick_ten_domain_benchmarks(self) -> None:
        import run_benchmarks as bm
        import non_von_neumann_epoch_and_untime_control as nvn
        from unittest.mock import patch

        with patch.object(nvn, "retime_window8", wraps=nvn.retime_window8) as retime:
            rep = bm.run_ten_domain_benchmarks(quick=True)
        # All fifteen nonzero slip patterns must reach the timing operation.
        masks = set()
        for call in retime.call_args_list:
            arrivals, expected = call.args[:2]
            masks.add(sum(1 << i for i, (a, e) in enumerate(zip(arrivals, expected)) if a != e))
        self.assertTrue({nvn.rm13_encode_info4(i) for i in range(1, 16)} <= masks)
        self.assertEqual(rep["status"], "PASS")
        self.assertEqual(rep["domains_benchmarked"], 10)

    def test_hydrogen_five_class_tessellation_and_spectroscopy(self) -> None:
        import hydrogen_embedded_lens_eversion as hele
        import projection_artifact_spectroscopy as pas

        F = Fraction
        self.assertEqual(hele.classify_5way([[F(0), F(0)], [F(0), F(0)]]), "NONE")
        self.assertEqual(hele.classify_5way([[F(1), F(0)], [F(0), F(1)], [F(1), F(1)]]), "UNSYM")
        self.assertEqual(hele.classify_5way([[F(2), F(1)], [F(1), F(3)]]), "SYM")
        self.assertEqual(hele.classify_5way([[F(0), F(2)], [F(-2), F(0)]]), "ASYM")
        self.assertEqual(hele.classify_5way([[F(1), F(2)], [F(0), F(3)]]), "NONSYM")

        h13 = hele.verify_h13_ker_and_majorana_five_class_tessellation()
        self.assertEqual(h13["majorana_16_dirac_bilinears"], {"SYM": 10, "ASYM": 6, "NONSYM": 0, "NONE": 0, "UNSYM": 0})
        self.assertEqual(h13["two_species_majorana_tensor_8x8"]["SYM_dirac_x_ASYM_flavor_transition"], "ASYM")
        self.assertEqual(h13["minimal_5x5_seesaw_schur_m_nu"]["guaranteed_massless_modes"], 1)

        v1 = pas.verify_v1_reversible_readout_and_basis_duality()
        self.assertEqual(v1["sigma_delta_recovered_states"], 42)
        v7 = pas.verify_v7_discrete_continuum_scale_separation()
        self.assertEqual(v7["desarguesian_saturation_unique_d"], [3])

    def test_svg_visual_assets_in_sync(self) -> None:
        proc = subprocess.run(
            [sys.executable, "-B", str(REPO_ROOT / "methodologies" / "generate_visual_assets.py"), "--check"],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr or proc.stdout)

    def test_benchmark_figure_preserves_epoch_and_alternative_faults(self) -> None:
        for name in ("benchmark_dominance_and_phase.svg", "benchmark_dominance_and_phase_light.svg"):
            with self.subTest(name=name):
                svg = ET.parse(REPO_ROOT / "assets" / name)
                _, spike = svg.findall("{*}polyline")
                points = [tuple(map(float, pair.split(","))) for pair in spike.get("points").split()]
                self.assertEqual(len(points), 60)
                self.assertEqual(min(range(60), key=lambda k: points[k][1]), 30)
                band, = svg.findall("{*}rect[@fill-opacity='0.5']")
                left = float(band.get("x"))
                right = left + float(band.get("width"))
                self.assertEqual([i for i, (x, _) in enumerate(points) if left <= x <= right], [30, 31, 32])
                labels = {t.text.strip() for t in svg.findall("{*}text") if t.text}
                self.assertIn("Single spike: 59/60 below 0.20 mm; 57/60 in calm epochs", labels)
                self.assertTrue({"25/2", "10,15"} <= labels)
                dashed = svg.findall("{*}line[@stroke-dasharray='5,3']")
                self.assertEqual(len(dashed), 2)
                node_labels = [t for t in svg.findall("{*}text") if t.text in ("3", "7", "10,15")]
                circles = svg.findall("{*}circle")
                def node_at(x, y):
                    # Match the label inside the actual node at this end of the line.
                    circle, = [c for c in circles if c.get("cx") == x and c.get("cy") == y]
                    radius = float(circle.get("r"))
                    label, = [t.text for t in node_labels if t.get("x") == x
                              and abs(float(t.get("y")) - float(y)) < radius]
                    return label
                faults = {(node_at(edge.get("x1"), edge.get("y1")),
                           node_at(edge.get("x2"), edge.get("y2"))) for edge in dashed}
                self.assertEqual(faults, {("3", "10,15"), ("7", "10,15")})


if __name__ == "__main__":
    unittest.main()
