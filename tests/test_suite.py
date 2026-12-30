#!/usr/bin/env python3
"""Standard-Library `unittest` Discovery Suite for `TheCosmicPattern/dossiers`.

Allows any developer, researcher, or CI runner to execute:
    python3 -m unittest discover -s tests -v
with zero external packages installed.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations, permutations
import ast
import os
from pathlib import Path
import re
import subprocess
import sys
import textwrap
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


LINES = ((0, 1), (1, 3), (0, 2), (2, 3), (1, 2))
SURVEYS = ((3, 7, 7, 8, 4), (8, 7, 7, 3, 4))


def possible_repairs(report):
    """Independently propagate the four retained readings from site zero."""
    for omitted in LINES:
        kept = [(edge, y) for edge, y in zip(LINES, report) if edge != omitted]
        h = {0: 0}
        # Removing any one line leaves this graph connected. Each omission
        # admits at most one grounded assignment, even if some heights tie.
        while len(h) < 4:
            before = len(h)
            for (u, v), y in kept:
                if u in h:
                    h.setdefault(v, h[u] + y)
                if v in h:
                    h.setdefault(u, h[v] - y)
            if len(h) == before:
                raise ValueError("disconnected survey")
        wrong = [edge for edge, y in zip(LINES, report) if h[edge[1]] - h[edge[0]] != y]
        if wrong == [omitted]:
            yield tuple(h[i] for i in range(4)), omitted


class TestCosmicPatternCore(unittest.TestCase):
    """Fast deterministic unit tests covering de-centered theorems, BBP/FD MRI, & benchmarks."""

    def test_published_examples(self) -> None:
        # A module can pass while a copied derivative or a claimed closure
        # fails. Run exactly what a visitor can paste, each in a fresh process.
        guide = (REPO_ROOT / "ECOSYSTEM_OUTREACH_AND_PR_PLAYBOOK.md").read_text(encoding="utf-8")
        sections = re.split(r"^## (?!License)", guide, flags=re.M)[1:]
        self.assertEqual(len(sections), 6)
        for section in sections:
            with self.subTest(section=section.splitlines()[0]):
                blocks = re.findall(r"^ *```python\n(.*?)^ *``` *$", section, re.M | re.S)
                self.assertEqual(len(blocks), 1)
                code = textwrap.dedent(blocks[0])
                self.assertTrue(any(isinstance(n, ast.Assert) for n in ast.walk(ast.parse(code))))
                run = subprocess.run([sys.executable, "-I", "-B", "-W", "error", "-c", code],
                                     capture_output=True, text=True)
                self.assertEqual(run.returncode, 0, run.stderr)

        # A correct intersection can have an invalid parent. Check the
        # printed pair in this code's coordinate order, including the rival.
        from relational_schema_repair_and_polarized_horn import hamming_743_and_844_codes
        _, _, codewords, _ = hamming_743_and_844_codes()
        example = guide.split("## 5. ", 1)[1].split("## ", 1)[0]
        a, b, meet, rival = (int(x, 16) for x in re.findall(r"0x[0-9A-F]{2}", example))
        self.assertIn(a, codewords)
        self.assertIn(b, codewords)
        self.assertNotIn(rival, codewords)
        self.assertEqual(a & b, meet)
        self.assertEqual(rival & b, meet)
        self.assertNotIn(meet, codewords)

    def test_verification_requires_assertions(self) -> None:
        # A broken import would also return nonzero. Require the diagnostic
        # from the selected verifier before it can report success.
        for owner, script, args in (
            ("Release", "methodologies/cleanroom_and_sync_gate.py", ["--sync-check"]),
            ("Benchmark", "benchmarks/run_benchmarks.py", ["--quick"]),
            ("Figure", "methodologies/generate_visual_assets.py", ["--check"]),
            ("Position", "demonstrators/rope_way_extrapolation_and_barycentric_kv.py", ["--json"]),
        ):
            for flags, setting in ((["-O"], "0"), ([], "1")):
                with self.subTest(script=script, flags=flags, setting=setting):
                    result = subprocess.run(
                        [sys.executable, "-B", *flags, script, *args], cwd=REPO_ROOT,
                        env=dict(os.environ, PYTHONOPTIMIZE=setting), capture_output=True, text=True,
                    )
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(f"{owner} verification requires assertions.", result.stderr)
                    self.assertEqual(result.stdout, "")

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
        self.assertEqual(sum(row["ns"] for row in rep["benchmarks"]), rep["total_elapsed_ns"])
        for row in rep["benchmarks"]:
            self.assertEqual(Fraction(row["ms"]) * 1_000_000, row["ns"])
        diamond, = [row for row in rep["benchmarks"] if row["id"] == "BM-05"]
        self.assertEqual(diamond["shared_half_turn"]["2"], {"infimum": "12", "rational_steps": 0})
        self.assertIn("Diamond: 2 repairs", diamond["key_gain"])
        self.assertIn("measure 30", diamond["key_gain"])
        self.assertEqual(diamond["return_trip"], {
            "reports": [3, 7, 7, 3, 7], "30": -7, "summit_by_repeat_12": {"5": "8", "7": "10"}})
        self.assertEqual(len(diamond["surveys"]), len(SURVEYS))
        for report, data in zip(SURVEYS, diamond["surveys"]):
            self.assertEqual(data["reports"], {f"{u}{v}": str(y) for (u, v), y in zip(LINES, report)})
            self.assertCountEqual(data["repairs"], [
                {"heights": list(map(str, h)), "fault": f"{u}{v}",
                 "report_minus_rise": str(report[LINES.index((u, v))] - (h[v] - h[u]))}
                for h, (u, v) in possible_repairs(report)])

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

    def test_diamond_measurements(self) -> None:
        import run_benchmarks as bm

        # The closed outside loop can hide a common offset. Keep the two
        # complete histories until the return device repeats the crosspiece.
        for u in (1, -2, Fraction(1, 10**120)):
            report = (3, 7, 7, 3, 4 + 3*u)
            back = 3*u - 10
            trips = bm.survey_return(report, back)
            five = ((0, 3, 7, 10), (1, 2), 3*u, 4 + 3*u)
            one = ((0, 3-u, 7-u, 10-2*u), "shared", u, 4 + u)
            self.assertCountEqual([(t.repair.heights, t.device, t.offset, t.reading((1, 2)))
                                   for t in trips], [five, one], "lost equipment history")
            for heights, _, _, repeat in (five, one):
                result, = bm.survey_return(report, back, repeat)
                self.assertEqual(result.repair.heights, heights)
            self.assertFalse(bm.survey_return(report, back, 4 + 2*u))
        for report in SURVEYS:
            # The same heights can survive under different equipment.
            for back, summit in [(5, 0), (0, 5), (-10, 10), (-15, 15)]:
                trips = bm.survey_return(report, back)
                common, = [t for t in trips if t.device == "shared"]
                self.assertEqual(common.repair.heights[3], summit)
                self.assertEqual({t.repair.heights for t in trips}, {common.repair.heights})
                self.assertEqual(len(trips), 5 if summit in (10, 15) else 1)
            self.assertFalse(bm.survey_return(report, -7))

        self.assertEqual(bm.DIAMOND_EDGES, LINES)
        self.assertEqual((bm.DIAMOND_REPORT, bm.MOVED_REPORT), SURVEYS)
        for report in ((3, 7, 7, 3, 4), (3, 7, 0, 3, 5)):
            self.assertEqual(bm.survey_repairs(report), ())
        with self.assertRaises(ValueError):
            bm.survey_repairs((3, 7, None, 3, 5))

        # Try every fault location. Keep the injected sign and the old
        # instrument identity out of the unidentified-device experiment.
        for index in range(len(LINES)):
            for delta in (5, -5, Fraction(1, 7), Fraction(-1, 10**30)):
                report = [3, 7, 7, 3, 4]
                report[index] += delta
                repairs = bm.survey_repairs(report)
                expected = sorted(possible_repairs(report))
                self.assertEqual([(r.heights, r.fault) for r in repairs], expected)
                for device in (None, *LINES, "unknown"):
                    separate = []
                    for i, j in permutations(range(4), 2):
                        readings = []
                        for (h, _), repair in zip(expected, repairs):
                            # Reuse displaces the old observed rise by the
                            # change of true rise on this same assignment.
                            old = LINES if device == "unknown" else [device] if device else []
                            values = {report[LINES.index((u, v))] + h[j] - h[i] - h[v] + h[u]
                                      for u, v in old} if old else {h[j] - h[i]}
                            self.assertEqual(repair.predictions((i, j), device=device), values)
                            readings.append(values)
                        if len(readings) == 2 and readings[0].isdisjoint(readings[1]):
                            separate.append((i, j))
                    self.assertCountEqual(bm.survey_choices(repairs, device=device), separate)
                    if device == "unknown" and len(repairs) == 2:
                        self.assertIn((3, 0), separate)
                        self.assertNotIn((0, 3), separate)

        # Forward lines only. One device gives a shared offset. Distinct
        # devices can each contribute the single bias at most once per repair.
        forward = tuple(combinations(range(4), 2))
        for assignment in ("same", "distinct"):
            minimal = set()
            for size in range(1, len(LINES) + 1):
                for probes in combinations(forward, size):
                    decisive = True
                    for report, moving in zip(SURVEYS, ({3}, {1, 2, 3})):
                        a, b = bm.survey_repairs(report)
                        first, second = ({values for _, values in r.transcripts(probes, assignment=assignment)}
                                         for r in (a, b))
                        count = sum(u not in moving and v in moving for u, v in probes)
                        # With all five devices, both assignments must use
                        # the bad one. Every five-line selection crosses at least twice.
                        predicted = 0 < count < size if assignment == "same" else count >= 3
                        self.assertEqual(first.isdisjoint(second), predicted, "joint calibration")
                        decisive &= predicted
                    if decisive and not any(old.issubset(probes) for old in minimal):
                        minimal.add(frozenset(probes))
            expected = ({"01 13", "01 23", "02 13", "02 23", "03 12"} if assignment == "same"
                        else {"01 02 03 13 23"})
            self.assertEqual({" ".join(f"{u}{v}" for u, v in sorted(p)) for p in minimal}, expected)

    def check_survey(self, svg, reading):
        title, = svg.findall("{*}title")
        desc, = svg.findall("{*}desc")
        self.assertEqual(svg.get("role"), "img")
        self.assertEqual(svg.get("aria-labelledby"), title.get("id"))
        self.assertEqual(svg.get("aria-describedby"), desc.get("id"))
        self.assertIn("survey", title.text)
        cards = svg.findall("{*}g[@class='survey']")
        self.assertEqual(len(cards), len(SURVEYS), "missing survey")
        spoken = []
        for name, report, card in zip(("Original", "Changed"), SURVEYS, cards):
            repairs = sorted(possible_repairs(report))
            rows = [t.text for t in card.findall("{*}text")]
            self.assertEqual(len(rows), 3 + len(repairs), "missing complete repair")
            self.assertEqual(rows[0], f"{name} rises (01, 13, 02, 23, 12) = " + ", ".join(map(str, report)))
            for label, (h, (u, v)) in zip(rows[1:], repairs):
                self.assertEqual(label, f"Fix {u}{v} to {h[v] - h[u]} · heights {h} · rise 13 = {h[3] - h[1]}",
                                 "incorrect joint heights")
            # A new independent reading rules out exactly the incompatible
            # rows. It cannot create a solution by mixing heights across rows.
            if reading is None:
                verdict = "No calibrated rise supplied. Both repairs remain possible."
            else:
                keep = [str(h[3]) for h, _ in repairs if h[3] == h[1] + reading]
                outcome = "site 3 must be " + " or ".join(keep) if keep else "no repair fits"
                verdict = f"Calibrated rise 13 = {reading} → {outcome}."
            self.assertEqual(rows[-2], verdict, "wrong calibration verdict")
            # Two distinct one-error repairs disagree on their two faulty
            # lines. The other three observations must be right under both.
            choices = " or ".join(sorted(f"{u}{v}" for _, (u, v) in repairs))
            self.assertEqual(rows[-1], f"Before the extra reading, choose {choices} to settle the tie.")
            spoken.extend([s + "." for s in rows[:-2]] + rows[-2:])
        common = "Rise 12 is 4 in every repair of both surveys."
        self.assertIn(common, [t.text for t in svg.iterfind(".//{*}text")])
        self.assertTrue(desc.text.endswith(" ".join(spoken + [common])), "wrong spoken survey")

        plots = svg.findall("{*}g[@class='diamond']")
        expected = [((0, Fraction(29, 8), Fraction(51, 8), Fraction(25, 2)), None)]
        expected.extend(sorted(possible_repairs(SURVEYS[0])))
        self.assertEqual(len(plots), len(expected), "missing diamond")
        for group, (h, fault) in zip(plots, expected):
            # Read the sites by position. Reordering the XML or keeping the
            # number of dashed edges fixed says nothing about their endpoints.
            nodes = sorted((float(c.get("cy")), float(c.get("cx")), float(c.get("r")))
                           for c in group.findall("{*}circle"))
            self.assertEqual(len(nodes), 4)
            sites = {(x, y): i for i, (y, x, _) in enumerate(nodes)}
            labels = group.findall("{*}text")
            self.assertEqual(len(labels), 5)
            self.assertIn(f"Repair {fault[0]}{fault[1]}" if fault else "Least squares", [t.text for t in labels])
            for (y, x, radius), height in zip(nodes, h):
                self.assertEqual([t.text for t in labels if float(t.get("x")) == x
                                  and abs(float(t.get("y")) - y) < radius], [str(height)], "wrong node")
            drawn = []
            for line in group.findall("{*}line"):
                edge = tuple(sites[float(line.get("x"+end)), float(line.get("y"+end))] for end in "12")
                self.assertEqual(line.get("stroke-dasharray"), "5,3" if edge == fault else None,
                                 "wrong dashed line")
                drawn.append(edge)
            self.assertCountEqual(drawn, LINES)

    def test_benchmark_figure_preserves_epoch_and_alternative_faults(self) -> None:
        import generate_visual_assets as drawings

        # An embedded image may expose only its alt text. Check the adjoining
        # plain-text alternative directly against the independent reconstructions.
        page = (REPO_ROOT / "assets" / "README.md").read_text(encoding="utf-8")
        table = page.split("| Survey | Change one rise |", 1)[-1].split("\n\n", 1)[0]
        actual = [tuple(cell.strip() for cell in row.split("|")[1:-1])
                  for row in table.splitlines()[2:]]
        expected = [(name, f"{u}{v} to {h[v] - h[u]}", ", ".join(map(str, h)), str(h[3] - h[1]))
                    for name, report in zip(("Original", "Changed"), SURVEYS)
                    for h, (u, v) in possible_repairs(report)]
        self.assertCountEqual(actual, expected, "incorrect text alternative")
        for light in (False, True):
            name = "benchmark_dominance_and_phase" + ("_light" if light else "") + ".svg"
            with self.subTest(name=name):
                svg = ET.parse(REPO_ROOT / "assets" / name).getroot()
                drift, spike = svg.findall("{*}polyline")
                limits = svg.findall("{*}line[@stroke-dasharray='4,3']")
                self.assertEqual(len(limits), 2)
                for trace, limit, high in ((drift, limits[0], []), (spike, limits[1], [30])):
                    points = [tuple(map(float, p.split(","))) for p in trace.get("points").split()]
                    self.assertEqual(len(points), 60)
                    # A second peak can leave the first maximum and band unchanged.
                    self.assertEqual([k for k, (_, y) in enumerate(points) if y <= float(limit.get("y1"))],
                                     high, "wrong cutoff crossings")
                band, = svg.findall("{*}rect[@fill-opacity='0.5']")
                left = float(band.get("x"))
                right = left + float(band.get("width"))
                self.assertEqual([i for i, (x, _) in enumerate(points) if left <= x <= right],
                                 [30, 31, 32], "misplaced epoch")
                labels = [t.text.strip() for t in svg.findall("{*}text") if t.text]
                self.assertIn("Single spike: 59/60 below 0.20 mm; 57/60 in calm epochs", labels)
                self.assertIn("Drift: 60/60 below 0.20 mm; 0/60 in calm epochs", labels)
                self.check_survey(svg, 7)
                for measured in (None, 12, 0, 7, Fraction(19, 2)):
                    self.check_survey(ET.fromstring(drawings.build_benchmark_dominance_svg(
                        light, calibrated=measured)), measured)


if __name__ == "__main__":
    unittest.main()
