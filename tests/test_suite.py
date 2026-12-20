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

    def test_svg_visual_assets_in_sync(self) -> None:
        proc = subprocess.run(
            [sys.executable, "-B", str(REPO_ROOT / "methodologies" / "generate_visual_assets.py"), "--check"],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr or proc.stdout)


if __name__ == "__main__":
    unittest.main()
