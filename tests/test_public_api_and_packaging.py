#!/usr/bin/env python3
"""Unit tests for the public `cosmic_pattern` library API, doctests, and GitHub standards."""
from __future__ import annotations

import doctest
from fractions import Fraction
from pathlib import Path
import re
import sys
import unittest

REPO_ROOT = Path(__file__).resolve().parents[1]
INSTALLED = __name__ == "__main__" and "--installed" in sys.argv
if INSTALLED:
    sys.argv.remove("--installed")
    if not sys.flags.isolated:
        raise SystemExit("Use python -I to check the installed package.")
elif str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import cosmic_pattern


class TestPublicApiAndGitHubStandards(unittest.TestCase):
    def test_concepts_index_lists_each_authored_guide_once(self):
        concepts = REPO_ROOT / "CONCEPTS"
        expected = sorted(p.name for p in concepts.glob("*.md")
                          if p.name not in {"README.md", "00_SCENE_AND_INDEX_ATLAS.md"})
        index = (concepts / "README.md").read_text(encoding="utf-8")
        links = re.findall(r"^\| `\d+` \|.*?\]\(([^)]+)\) \|$", index, re.MULTILINE)
        self.assertCountEqual(links, expected)
        self.assertIn("#what-can-the-spaces-and-digits-discern-together)", index)
        self.assertIn("docs/PROOFS_AND_PLAYBOOKS.md)", index)

    def test_memory_response_through_a_gap(self):
        from demonstrators.rope_way_extrapolation_and_barycentric_kv import (
            local_response_slots, lse_knot_merge, lse_knot_singleton)
        import math

        def moments(rows):
            return [[sum(w*(1 if i == 0 else v[i-1])*(1 if j == 0 else k[j-1])
                         for w, k, v in rows)
                     for j in range(1+len(rows[0][1]))]
                    for i in range(1+len(rows[0][2]))]

        def response(rows, q):
            knots = [lse_knot_singleton(math.log(w)+q*k[1], v) for w,k,v in rows]
            head = knots[0]
            for knot in knots[1:]:
                head = lse_knot_merge(head, knot)
            return head[2][0]

        block = [(1, (x,y), (y,)) for x in (-2,2) for y in (-1,1)]
        wrong = [(2, (x,0), (0,)) for x in (-2,2)]
        slots = local_response_slots(block)
        self.assertEqual(len(slots), 2)
        self.assertEqual(response(wrong, 0), response(block, 0))
        for q in (-1, 1):
            self.assertEqual(response(wrong, q), 0)
            self.assertAlmostEqual(response(slots, q), math.tanh(q))
            self.assertAlmostEqual(response(block, q), math.tanh(q))
        # At this query the block averages agree. A shared zero-valued entry
        # exposes the change in their unnormalized weights.
        def corner_totals(rows):
            mass = total = Fraction(0)
            for weight, (x, y), (value,) in rows:
                scaled = weight * Fraction(2) ** (x // 2 + y)
                mass += scaled
                total += scaled * value
            return total, mass

        collapsed = [(2, (0, y), (y,)) for y in (-1, 1)]
        for rows, expected, with_zero in (
                (block, (Fraction(15, 4), Fraction(25, 4)), Fraction(15, 29)),
                (collapsed, (3, 5), Fraction(1, 2))):
            total, mass = corner_totals(rows)
            self.assertEqual((total, mass), expected)
            self.assertEqual(total / mass, Fraction(3, 5))
            self.assertEqual(total / (mass + 1), with_zero)
            head = None
            for w, (x, y), value in rows:
                log_weight = math.log(w) + (x / 2 + y) * math.log(2)
                entry = lse_knot_singleton(log_weight, value)
                head = entry if head is None else lse_knot_merge(head, entry)
            self.assertAlmostEqual(head[2][0], 3/5)
            extended = lse_knot_merge(head, lse_knot_singleton(0, (0,)))
            self.assertAlmostEqual(extended[2][0], float(with_zero))

        # Full rank with unequal masses and a zero-valued occurrence.
        cloud = [(2,(0,0),(0,0)), (3,(1,0),(0,2)), (5,(0,1),(1,0))]
        flat = [(1,(0,y),(3,)) for y in (-1,1)]
        for rows, size in ((block,2), (cloud,3), (flat,1)):
            small = local_response_slots(rows)
            self.assertEqual(len(small), size)
            self.assertEqual(moments(rows), moments(small))
        # Same mass and first response, different curvature under extension.
        add = [(1,(0,0),(0,))]
        self.assertNotAlmostEqual(response(flat+add, 1), response(local_response_slots(flat)+add, 1))
        # Eight distinct keys, seven distinct values. An occupied repeat
        # reduces the local minimum, but loses mass at a displaced query.
        basis = [tuple(int(i == j) for i in range(8)) for j in range(8)]
        repeated = [(1, basis[i], basis[1 if i == 4 else i]) for i in range(8)]
        reduced = local_response_slots(repeated)
        self.assertEqual(len(reduced), 7)
        self.assertEqual(moments(repeated), moments(reduced))
        mean_key = tuple(Fraction(a+b, 2) for a,b in zip(basis[1], basis[4]))
        joined = [row for i,row in enumerate(repeated) if i not in (1,4)]
        joined.append((2, mean_key, basis[1]))
        self.assertEqual(moments(repeated), moments(joined))
        # With these basis keys the omitted coordinate of the key sum is
        # zero for every reweighting of survivors. The original sum is one.
        for omitted, key in enumerate(basis):
            survivors = [row for row in repeated if row[1] != key]
            self.assertTrue(all(k[omitted] == 0 for _, k, _ in survivors))
            self.assertEqual(moments(repeated)[0][1 + omitted], 1)
        self.assertNotIn(mean_key, basis)
        # Moving along coordinate 0 leaves both repeat scores unchanged.
        # Moving along coordinate 1 scales one by four, the other by one,
        # and the midpoint by two. The original mass is then larger by one.
        for axis, expected_gap in ((0, 0), (1, 1)):
            original_mass = sum(w * 2**int(2*k[axis]) for w, k, _ in repeated)
            joined_mass = sum(w * 2**int(2*k[axis]) for w, k, _ in joined)
            self.assertEqual(original_mass - joined_mass, expected_gap)
        self.assertAlmostEqual(response(repeated, math.log(4)), 1/11)
        self.assertAlmostEqual(response(joined, math.log(4)), 1/10)
        for invalid in ([], [(0,(1,),(1,))], block+cloud):
            with self.assertRaises(ValueError):
                local_response_slots(invalid)

    def test_public_api_exports_and_doctests(self) -> None:
        if INSTALLED:
            from importlib.metadata import distribution
            dist = distribution("the-cosmic-pattern")
            self.assertEqual(dist.version, cosmic_pattern.__version__)
            # A successful import can otherwise come from the checkout
            # while the wheel omits a module or the typing marker.
            path = Path(cosmic_pattern.__file__).resolve()
            self.assertNotEqual(path, (REPO_ROOT/"cosmic_pattern/__init__.py").resolve())
            self.assertEqual(path, dist.locate_file("cosmic_pattern/__init__.py").resolve())
            self.assertTrue(path.with_name("py.typed").is_file())
        self.assertEqual(cosmic_pattern.__version__, "1.4.0")
        pyproj = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
        cff = (REPO_ROOT / "CITATION.cff").read_text(encoding="utf-8")
        self.assertIn(f'version = "{cosmic_pattern.__version__}"', pyproj)
        self.assertIn(f'version: "{cosmic_pattern.__version__}"', cff)
        # Every function deliberately imported into the facade has a public
        # name. In particular, catch an export dropped only from __all__.
        names = [name for name, f in vars(cosmic_pattern).items()
                 if callable(f) and f.__module__.startswith("demonstrators.")]
        self.assertCountEqual(cosmic_pattern.__all__, ["__version__", *names])
        if INSTALLED:
            # The facade and version can survive substitution of one solver.
            # Check the files that supplied the functions we actually got.
            members = {str(p) for p in dist.files or ()}
            modules = {getattr(cosmic_pattern, name).__module__ for name in names}
            for module in sorted(modules | {cosmic_pattern.__name__}):
                loaded = Path(sys.modules[module].__file__).resolve()
                rel = module.replace(".", "/") + ("/__init__.py" if module == "cosmic_pattern" else ".py")
                self.assertIn(rel, members)
                self.assertEqual(loaded, dist.locate_file(rel).resolve())
                self.assertEqual(loaded.read_bytes(), (REPO_ROOT/rel).read_bytes(),
                                 f"installed source differs at {rel}")
            self.assertIn("cosmic_pattern/py.typed", members)
        # A synchronized omission from the imports and the public list
        # would still pass their comparison. Exercise the two decisions.
        self.assertEqual(cosmic_pattern.shared_spellings(
            [("Υ",None,69,0),("1",None,49,0),("A",None,97,1)]), {"bit":"υ1a"})
        report = dict(u=Fraction(1,4), v=Fraction(3,4), w_u=3, w_v=3,
                      Z0=Fraction(3,2), Z1=Fraction(3,4), Z2=Fraction(13,32)+Fraction(1,10**120))
        corrected = cosmic_pattern.recover_beta_window(report, max_height=2, errors=1)
        self.assertEqual(corrected["disagreements"], ("Z2",))
        self.assertEqual(corrected["readings"]["Z2"], Fraction(13,32))
        for sym in cosmic_pattern.__all__:
            self.assertTrue(hasattr(cosmic_pattern, sym), f"Missing exported symbol: {sym}")
            if sym != "__version__":
                self.assertTrue(callable(getattr(cosmic_pattern, sym)), f"Exported symbol not callable: {sym}")
        failures, attempted = doctest.testmod(cosmic_pattern, verbose=False)
        self.assertEqual(failures, 0)
        self.assertGreaterEqual(attempted, 16)

    def test_release_claims_at_their_uses(self):
        from unittest.mock import patch
        from methodologies import cleanroom_and_sync_gate as gate
        read = Path.read_text
        guide = REPO_ROOT / "README.md"
        # The directory supplies the roster, independently of which
        # number remains elsewhere on a page.
        n = len([p for p in (REPO_ROOT/"demonstrators").glob("*.py")
                 if p.name not in ("__init__.py", "run_all.py")])
        version = cosmic_pattern.__version__
        link = "[Citation](CITATION.cff)"
        entry = ("@software{example,\n  url = {https://github.com/TheCosmicPattern/dossiers},\n"
                 "  version = {%s}\n}")
        stale = entry % (version + ".1")
        for text, reason in (
            (link, None),
            (link + "\n" + entry % version, None),
            (link + "\n" + entry % version + "\n" + stale, "software citation version"),
            (entry % version, "local citation link"),
            (f"{link}\n{n} tests and {n+1} standalone demonstrators", "expected"),
        ):
            def read_guide(path, *args, **kwargs):
                return text if path == guide else read(path, *args, **kwargs)
            with patch.object(Path, "read_text", read_guide):
                report = gate.run_bidirectional_sync_check(REPO_ROOT)
            hits = [s for s in report["stale_count_or_state_hits"] if s.startswith("README.md:")]
            if reason is None:
                self.assertEqual(hits, [])
            else:
                self.assertTrue(any(reason in s for s in hits), (reason, hits))

    def test_encoded_displacement_range(self) -> None:
        segment = cosmic_pattern.dual_plane_fd_epoch_segment
        self.assertEqual(segment([0, 0.200, 255]), segment([0, 0xCC, 255]))
        for value in (-1, 256):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "index 1"):
                segment([0, value])

    def test_core_library_calls(self) -> None:
        # A second copy reweights the same edge. An extra disjoint path
        # supplies two different edges. Only the first loses attainment.
        turn = cosmic_pattern.shared_half_turn
        unit, = turn(2, 1)[1]
        self.assertEqual(unit, [[1, 0, 0], [0, 1, 0], [0, 0, 1]])
        self.assertEqual(turn(2, 2), (12, ()), "unattainable half-turn cost")
        self.assertEqual(turn(4, 2), (16, (unit,)))
        # Generate both signs directly on the rational unit circle.
        for t in (Fraction(1, 2), Fraction(1, 10**120)):
            c, s = (1-t*t)/(1+t*t), 2*t/(1+t*t)
            w = 1/c
            cost, steps = turn(2, w)
            self.assertCountEqual(steps, [[[c, -v, 0], [v, c, 0], [0, 0, 1]] for v in (s, -s)])
            self.assertEqual(cost, 16-8*c)
            self.assertLess(cost, 8*w)
        for paths, weight in ((0, 1), (2, 0), (True, 1), (2, 1.01)):
            with self.assertRaises(ValueError):
                turn(paths, weight)

        # Zero reports also admit a shifted site whenever both incident
        # edges can be wrong. Each choice leaves one different edge intact.
        decode = cosmic_pattern.cographic_sparse_fault_decode
        sides = [(0, 1), (1, 2), (2, 0)]
        loop = decode(3, sides, [0, 0, 0], 2)
        self.assertEqual(loop["minimum_exact_vertices"], [0, 1, 2])
        self.assertEqual(loop["certified_exact_vertices"], [0], "free height certified")
        families = loop["budget_families"]
        self.assertCountEqual((r["allowed_faults"] for r in families), [(0, 1), (0, 2), (1, 2)])
        for r in families:
            step, = r["shifts"]
            self.assertEqual(step[0], 0)
            self.assertEqual([i for i, (a, b) in enumerate(sides) if step[a] != step[b]],
                             list(r["allowed_faults"]))
        # Two opposed measurements disagree by a nonzero rational.
        # The competing repairs survive even when 1 + delta rounds to 1.
        delta = Fraction(1, 10**120)
        pair = [(0, 1), (1, 0)]
        rivals = decode(2, pair, [1, -1 - delta], 1)
        self.assertCountEqual([p[1] for p in rivals["candidate_potentials"]], [1, 1 + delta])
        with self.assertRaisesRegex(ValueError, "no repair"):
            decode(2, pair, [1, -1 - delta], 0)
        with self.assertRaisesRegex(ValueError, "connected"):
            decode(3, pair, [1, -1], 0)

        # 1. Exact rational BBP shrinkage:
        y_sq = cosmic_pattern.bbp_forward_y_sq_rational(Fraction(16), Fraction(1), 16, 9)
        eta_sq = cosmic_pattern.bbp_frobenius_shrinker_sq_rational(y_sq, Fraction(49), Fraction(1))
        self.assertEqual((y_sq, eta_sq), (Fraction(50), Fraction(49, 50)))

        # 2. Endian-independent FD dual-plane segmentation:
        trace = [0.015] * 20 + [0.19] * 20
        seg = cosmic_pattern.dual_plane_fd_epoch_segment(trace)
        self.assertGreaterEqual(len(seg["epochs"]), 2)

        # 3. WAY-folded RoPE round-trip across 128K context:
        for pos in (0, 2047, 2048, 4095, 65537, 131071):
            k_oct, _w, p_f, _sig = cosmic_pattern.way_fold_position(pos, l0_window=2048)
            self.assertEqual(cosmic_pattern.way_unfold_position(k_oct, p_f, l0_window=2048), pos)

        # Equal orientation and local index can hide any even window offset.
        for width in (2, 7, 2048, 8192):
            positions = [0, width-1, width, 2*width, 7*width+1]
            for i in positions:
                k, _, f, sign = cosmic_pattern.way_fold_position(i, width)
                self.assertEqual(sign*f + cosmic_pattern.way_translation(k, width), i)
                for j in positions:
                    h, _, g, _ = cosmic_pattern.way_fold_position(j, width)
                    self.assertEqual(cosmic_pattern.cross_octave_signed_displacement(k, f, h, g, width), j-i)

        # 4. Euler reciprocal mass peeling & Dedekind-Kummer essential index p=2:
        mass = cosmic_pattern.euler_reciprocal_mass((3, 7, 11, 13, 37))
        self.assertEqual(mass, Fraction(37037, 17280))
        self.assertEqual(cosmic_pattern.peel_prime_set_from_euler_mass(mass), (3, 7, 11, 13, 37))
        dedekind_p2 = cosmic_pattern.resolve_dedekind_1878_cubic_essential_index_p2()
        self.assertEqual(dedekind_p2["kummer_valuations_of_2"], [1, 1, 1])

        # 5. Collatz Law-10/11 & [7,4,3] presentation deck exports:
        self.assertEqual(cosmic_pattern.zero_winding_delta_q((1, 1, 0, 0), 7), (0, 0, 1))
        self.assertEqual(cosmic_pattern.law10_column_carry_trace(27, 6)[5][1:], (3, 0, 2))
        self.assertEqual(cosmic_pattern.law10_column_carry_trace(-5, 6)[5][1:], (3, 1, 1))
        self.assertEqual(len(cosmic_pattern.hamming7_codewords()), 16)
        self.assertEqual(cosmic_pattern.hamming7_syn(ord("[")) ^ cosmic_pattern.hamming7_syn(ord(",")) ^ cosmic_pattern.hamming7_syn(ord("]")), 0)

        # 6. Carrier-free (N, 4) inclusion kernels, signed S(3,4,8) flags & compensated Mobius regimes:
        self.assertEqual([cosmic_pattern.inclusion_kernel_dimension(n, 4) for n in (7, 8, 9, 10)], [0, 14, 42, 90])
        row30 = (-73, -63, -51, -33, 27, 57, 63, 73)
        self.assertEqual(cosmic_pattern.exact_kstat_and_var2(row30)[4], Fraction(0))
        tomo = cosmic_pattern.steiner_s348_signed_flag_tomography(row30)
        self.assertEqual(tomo["distinct_score_count"], 30)
        self.assertTrue(tomo["signed_flag_is_nonsymmetric"])
        reg = cosmic_pattern.mobius_compensated_cumulant_regimes((-9, -9, -9, -4, 4, 9, 9, 9), pole=Fraction(0))
        self.assertEqual(reg["whole_var_k2"], Fraction(-1251, 20))
        self.assertEqual(reg["transformed_scaled_var_k2"], Fraction(11377341, 15680))
        self.assertTrue(reg["gaps_preserved"])

    def test_github_community_and_joss_files_present(self) -> None:
        required_files = (
            "README.md",
            "LICENSE",
            "NOTICE",
            "CITATION.cff",
            "pyproject.toml",
            "Makefile",
            "CONTRIBUTING.md",
            "CHANGELOG.md",
            "SECURITY.md",
            "CODE_OF_CONDUCT.md",
            ".github/workflows/verify.yml",
            ".github/PULL_REQUEST_TEMPLATE.md",
            ".github/dependabot.yml",
            ".github/ISSUE_TEMPLATE/bug_report.yml",
            ".github/ISSUE_TEMPLATE/mathematical_question.yml",
            "paper/paper.md",
            "paper/paper.bib",
        )
        # PEP 561 permits an empty marker. The actual documents need content.
        self.assertTrue((REPO_ROOT / "cosmic_pattern/py.typed").is_file())
        for rel in required_files:
            p = REPO_ROOT / rel
            self.assertTrue(p.is_file(), f"Missing standard GitHub file: {rel}")
            self.assertTrue(p.read_bytes().strip(), f"Empty standard GitHub file: {rel}")

        # Verify JOSS paper BibTeX citation keys resolve in paper.bib:
        paper_md = (REPO_ROOT / "paper" / "paper.md").read_text(encoding="utf-8")
        paper_bib = (REPO_ROOT / "paper" / "paper.bib").read_text(encoding="utf-8")
        cited_keys = set(re.findall(r"@([A-Za-z0-9_]+)", paper_md))
        bib_keys = set(re.findall(r"@\w+\{([A-Za-z0-9_]+),", paper_bib))
        self.assertTrue(cited_keys, "Expected citations in paper/paper.md")
        self.assertEqual(cited_keys - bib_keys, set(), f"Missing BibTeX entries: {cited_keys - bib_keys}")


if __name__ == "__main__":
    unittest.main()
