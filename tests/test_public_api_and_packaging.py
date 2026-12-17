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
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import cosmic_pattern


class TestPublicApiAndGitHubStandards(unittest.TestCase):
    def test_public_api_exports_and_doctests(self) -> None:
        self.assertEqual(cosmic_pattern.__version__, "1.4.0")
        pyproj = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
        cff = (REPO_ROOT / "CITATION.cff").read_text(encoding="utf-8")
        self.assertIn(f'version = "{cosmic_pattern.__version__}"', pyproj)
        self.assertIn(f'version: "{cosmic_pattern.__version__}"', cff)
        for sym in cosmic_pattern.__all__:
            self.assertTrue(hasattr(cosmic_pattern, sym), f"Missing exported symbol: {sym}")
            if sym != "__version__":
                self.assertTrue(callable(getattr(cosmic_pattern, sym)), f"Exported symbol not callable: {sym}")
        failures, attempted = doctest.testmod(cosmic_pattern, verbose=False)
        self.assertEqual(failures, 0)
        self.assertGreaterEqual(attempted, 16)

    def test_core_library_calls(self) -> None:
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
