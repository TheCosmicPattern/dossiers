#!/usr/bin/env python3
"""Bidirectional Live-Count Sync, Prose-Hygiene & Clean-Room Stranger-Export Gate.

Implements two complementary post-release protection layers for `TheCosmicPattern/dossiers`:

  1. `--sync-check` (Bidirectional Drift & Hygiene Gate `M6` / `M10`):
     - Reads live ground-truth counts directly from executable modules:
         * `n_demos`   = len(demonstrators/run_all.py::discover_demonstrators())  [21]
         * `n_pillars` = number of pillar keys in GENERAL_CONTINUATION_CERTIFICATE.json [12]
         * `n_roles`   = len(IMPLICATIVE_DOSSIER_ATLAS.json["roles"])  [139]
         * `n_fields`  = numbered field directories under FIELDS
     - Audits `README.md`, `CITATION.cff`, `pyproject.toml`, `.github/workflows/verify.yml`,
       `demonstrators/README.md`, `benchmarks/README.md`, `notebooks/README.md`, and every
       companion `org_constellation/**/README.md` to ensure ZERO stale demonstrator or continuum-pillar
       counts (`M10`), zero false `"<file> is empty/missing"` claims (`M10`), and zero leftover
       first-person session/round chronology (`M6`).

  2. `--cleanroom` (Stranger Tempdir Export & Per-File Standalone Gate `E1`..`E7`):
     - `E1`: Exports the repository via `tarfile` round-trip (excluding `.git`, `__pycache__`,
             `.DS_Store`, `.director`, `Claude outputs`) into a fresh `tempfile.TemporaryDirectory()`.
     - `E2`: Verifies zero `.pyc`, `__pycache__`, or `.DS_Store` artifacts inside the export.
     - `E3`: Verifies every relative Markdown link `[label](target)` and image `![alt](target)`
             across all exported `.md` files resolves strictly inside the exported root.
     - `E4`: Strips ambient `RX_*` and `PYTHONPATH` environment variables and runs:
               * `python3 -B -W error methodologies/cleanroom_and_sync_gate.py --unit`
               * `python3 -B -W error demonstrators/run_all.py`
               * `python3 -B -W error methodologies/generate_visual_assets.py --check`
               * `python3 -B -W error methodologies/generate_notebooks.py --check`
             strictly inside the isolated temp directory.
     - `E5`: Checks Python source for local home paths and selected literal absolute
             arguments to open and Path. Computed paths require separate review.
     - `E6`: Copies EVERY individual demonstrator `.py` file (`21/21`) alone into its own empty
             temporary directory (zero sibling files, zero repo tree, stripped env) and runs
             `python3 -B -W error <script>.py`, requiring success and nonempty output.
     - `E7`: Verifies all living character dossiers directly on disk inside the
             clean-room export (139 character paths, 165 active pages, 132 comparison
             passages, numeral diagnostics, link inventory, and algebraic bijections)
             without regenerating or overwriting authored Markdown prose.

Usage:
    python3 -B -W error methodologies/cleanroom_and_sync_gate.py --sync-check
    python3 -B -W error methodologies/cleanroom_and_sync_gate.py --standalone
    python3 -B -W error methodologies/cleanroom_and_sync_gate.py --sync-check --cleanroom
"""
from __future__ import annotations

import argparse
import ast
from concurrent.futures import ThreadPoolExecutor
from difflib import unified_diff
import io
import json
import os
from pathlib import Path
import re
import runpy
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time
import unittest
from typing import Dict, List, Optional, Sequence, Tuple

sys.dont_write_bytecode = True

METHODOLOGIES_DIR = Path(__file__).resolve().parent
DOSSIERS_ROOT = METHODOLOGIES_DIR.parent

EXCLUDED_TOP_DIRS = {".git", "__pycache__", ".director", "Claude outputs", ".pytest_cache", "build", "dist"}
EXCLUDED_FILE_NAMES = {".DS_Store", "AGENTS.md"}
EXCLUDED_SUFFIXES = {".pyc", ".pyo", ".egg-info"}

_MD_LINK_OR_IMG_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
_HTML_SRC_OR_SRCSET_RE = re.compile(r'\b(?:src|srcset)="([^"]+)"')
_STALE_CLAIM_RE = re.compile(
    r"`?([\w./-]+\.(?:md|py|json|ipynb|svg|toml|cff))`?\s+(?:is|remains|still)\s+(?:\*\*)?(?:empty|missing|absent|a stub)\b",
    re.IGNORECASE,
)
_PROCESS_NARRATION_RE = re.compile(
    r"\b(?:in round \d+|in pass \d+|earlier we|previously we)\b[^.\n]{0,60}\b(?:moved|renamed|wrote|added|removed|rewrote|fixed)\b",
    re.IGNORECASE,
)


def get_live_ground_truth_counts(root: Path = DOSSIERS_ROOT) -> Dict[str, int]:
    """Read live counts directly from executable code and JSON certificates."""
    demos_dir = root / "demonstrators"
    demo_scripts = sorted(
        p.name for p in demos_dir.glob("*.py") if p.is_file() and p.name not in {"run_all.py", "__init__.py"}
    )
    cert_gmc = json.loads((root / "methodologies" / "norms_methods" / "GENERAL_CONTINUATION_CERTIFICATE.json").read_text(encoding="utf-8"))
    pillar_keys = [k for k in cert_gmc.keys() if k.startswith("pillar_")]
    atlas = json.loads((root / "methodologies" / "norms_methods" / "IMPLICATIVE_DOSSIER_ATLAS.json").read_text(encoding="utf-8"))
    return {
        "demonstrators": len(demo_scripts),
        "pillars": len(pillar_keys),
        "roles": len(atlas.get("roles", {})),
        "fields": sum(p.is_dir() for p in (root / "FIELDS").glob("[0-9][0-9]_*")),
    }


def run_bidirectional_sync_check(root: Path = DOSSIERS_ROOT) -> Dict[str, object]:
    """Verify M6/M10 live count parity and stale-claim absence across key rollout surfaces."""
    counts = get_live_ground_truth_counts(root)
    n_demos = counts["demonstrators"]
    n_pillars = counts["pillars"]
    n_roles = counts["roles"]

    stale_hits: List[str] = []
    narration_hits: List[str] = []

    # Files that explicitly state total demonstrator count or continuum pillar count:
    demo_count_surfaces = (
        "README.md",
        "CITATION.cff",
        "pyproject.toml",
        "Makefile",
        ".github/workflows/verify.yml",
        "00_PROGRAM_PLAN.md",
        "CONTRIBUTING.md",
        "ARCHITECTURE_AND_BIDIRECTIONAL_SYNC.md",
        "ALPHABET_DOSSIER_INDEX.md",
        "WHY_2026_WORLD_IMPACT_AND_CORPUS_SYNTHESIS.md",
        "METHODS.md",
        "FIELDS/README.md",
        "tests/README.md",
        "methodologies/README.md",
        "demonstrators/README.md",
        "paper/paper.md",
        "org_constellation/README.md",
        "org_constellation/dot-github/profile/README.md",
        "org_constellation/the-cosmic-pattern/README.md",
    )
    pillar_only_surfaces = (
        "BIT_BY_BIT_GUIDE.md",
        "CONCEPTS/00_SCENE_AND_INDEX_ATLAS.md",
        "CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md",
        "CROSS_DOSSIER_SYNTHESIS_AND_EVOLUTION_LEDGER.md",
        "MANUAL_JARGON_AND_COINAGE_DICTIONARY.md",
    )
    stale_demo_re = re.compile(
        rf"\b(?!{n_demos}\b)(?:1[0-9]|2\d)\s+(?:world-first|pure-signal|standalone(?:\s+pure-signal|\s+problem|\s+reference)?)\s+(?:problem\s+|reference\s+)?(?:demonstrators|modules|scripts)\b",
        re.IGNORECASE,
    )
    stale_backtick_demo_re = re.compile(
        rf"`(?!{n_demos}`)(?:1[0-9]|2\d)`\s+(?:world-first|pure-signal|standalone|zero-import|demonstrators)",
        re.IGNORECASE,
    )
    stale_pillar_re = re.compile(
        rf"(?:\b|`)(?!{n_pillars}(?:\b|`))(?:8|9|10|11|1[3-9]|ten|eleven)(?:\b|`)\s+(?:parameter-free\s+)?(?:continuum|theorem)\s+pillars\b",
        re.IGNORECASE,
    )
    stale_pillar_word_re = re.compile(r"\b(?:Ten|Eleven)-Pillar\b", re.IGNORECASE)

    for rel in demo_count_surfaces:
        fp = root / rel
        if not fp.exists():
            stale_hits.append(f"{rel}: expected rollout surface missing")
            continue
        txt = fp.read_text(encoding="utf-8")
        if str(n_demos) not in txt:
            stale_hits.append(f"{rel}: does not mention current demonstrator count {n_demos}")
        for lineno, line in enumerate(txt.splitlines(), 1):
            if stale_demo_re.search(line) or stale_backtick_demo_re.search(line):
                stale_hits.append(f"{rel}:{lineno}: stale demonstrator count in: {line.strip()[:100]}")
            if stale_pillar_re.search(line) or stale_pillar_word_re.search(line):
                stale_hits.append(f"{rel}:{lineno}: stale continuum-pillar count in: {line.strip()[:100]}")

    for rel in pillar_only_surfaces:
        fp = root / rel
        if not fp.exists():
            stale_hits.append(f"{rel}: expected pillar surface missing")
            continue
        txt = fp.read_text(encoding="utf-8")
        for lineno, line in enumerate(txt.splitlines(), 1):
            # Historical delta ledger rows (`DELTA-51`, `DELTA-55`, `DELTA-56`) record past milestones; guard summary/scope lines:
            if rel == "CROSS_DOSSIER_SYNTHESIS_AND_EVOLUTION_LEDGER.md" and line.startswith("| **`DELTA-5"):
                continue
            if stale_pillar_re.search(line) or stale_pillar_word_re.search(line):
                stale_hits.append(f"{rel}:{lineno}: stale continuum-pillar count in: {line.strip()[:100]}")

    # Version parity across pyproject.toml, CITATION.cff, cosmic_pattern/__init__.py, README.md, SECURITY.md:
    pyproj_txt = (root / "pyproject.toml").read_text(encoding="utf-8")
    m_ver = re.search(r'^version\s*=\s*"([^"]+)"', pyproj_txt, re.M)
    if not m_ver:
        stale_hits.append("pyproject.toml: missing release version")
    else:
        live_ver = m_ver.group(1)
        ver_major_minor = ".".join(live_ver.split(".")[:2])
        for v_rel, v_pat in (
            ("CITATION.cff", f'version: "{live_ver}"'),
            ("cosmic_pattern/__init__.py", f'__version__ = "{live_ver}"'),
            ("README.md", f"version = {{{live_ver}}}"),
            ("SECURITY.md", f"`{ver_major_minor}.x`"),
        ):
            v_fp = root / v_rel
            if not v_fp.is_file() or v_pat not in v_fp.read_text(encoding="utf-8"):
                stale_hits.append(f"{v_rel}: version out of sync with pyproject.toml ({live_ver})")

    # Scan all active reader .md files for M6 process narration & M10 false empty/missing claims:
    for fp in sorted(root.rglob("*.md")):
        if any(part in EXCLUDED_TOP_DIRS or part in {"TEMPLATE"} for part in fp.parts):
            continue
        if fp.name in {"AGENTS.md", "MANUAL_JARGON_AND_COINAGE_DICTIONARY.md", "CROSS_DOSSIER_SYNTHESIS_AND_EVOLUTION_LEDGER.md"}:
            continue
        rel = fp.relative_to(root).as_posix()
        txt = fp.read_text(encoding="utf-8")
        # These study directories travel with Dossiers. Check code blocks too,
        # since an old setup command can recreate a retired publication route.
        for match in re.finditer(
            r"github[.]com[:/]TheCosmicPattern/(?:[.]github|the-cosmic-pattern|"
            r"complement-and-carry|ascii-hamming-silicon)(?:[.]git)?(?=$|[\s/)#?\x60])",
            txt, re.I,
        ):
            stale_hits.append(f"{rel}: obsolete repository route {match.group()}")
        in_fence = False
        for lineno, line in enumerate(txt.splitlines(), 1):
            if line.strip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            if _PROCESS_NARRATION_RE.search(line):
                narration_hits.append(f"{rel}:{lineno}: {line.strip()[:90]}")
            for m_st in _STALE_CLAIM_RE.finditer(line):
                ref = m_st.group(1)
                cands = [fp.parent / ref, root / ref]
                if any(c.exists() and c.stat().st_size > 0 for c in cands):
                    stale_hits.append(f"{rel}:{lineno}: claims {ref} is empty/missing while non-empty on disk")

    for name, expected in (("demonstrators", 21), ("fields", 8), ("roles", 139), ("pillars", 12)):
        if counts[name] != expected:
            stale_hits.append(f"{name}: expected {expected}, found {counts[name]}")
    ok = not stale_hits and not narration_hits
    return {
        "status": "PASS" if ok else "FAIL",
        "live_counts": counts,
        "stale_count_or_state_hits": stale_hits,
        "process_narration_hits": narration_hits,
    }


def _build_clean_tar_bytes(root: Path) -> Tuple[bytes, int]:
    """Pack tracked/distributable files of `root` into an in-memory tar archive."""
    buf = io.BytesIO()
    file_count = 0
    with tarfile.open(fileobj=buf, mode="w") as tf:
        for p in sorted(root.rglob("*")):
            if not p.is_file():
                continue
            rel_parts = p.relative_to(root).parts
            if any(part in EXCLUDED_TOP_DIRS or part.endswith(".egg-info") for part in rel_parts):
                continue
            if p.name in EXCLUDED_FILE_NAMES or p.suffix in EXCLUDED_SUFFIXES:
                continue
            arcname = p.relative_to(root).as_posix()
            tf.add(str(p), arcname=arcname, recursive=False)
            file_count += 1
    return buf.getvalue(), file_count


def rejects(test, reason, hits, expected):
    """Require this failure at this occurrence. A skip or unrelated crash cannot count."""
    result = unittest.TestResult()
    test.run(result)
    contact = expected.relative_to(DOSSIERS_ROOT) if isinstance(expected, Path) else expected
    if (hits != [expected] or result.testsRun != 1 or result.errors or result.skipped
            or len(result.failures) != 1 or reason not in result.failures[0][1].splitlines()[-1]):
        print(f"Missing predicted failure in {test.id()} at {contact}: {reason}, {result}, hits={hits}",
              file=sys.stderr)
        return False
    print(f"{test.id()} rejected {reason} at {contact}")
    return True


def require_rejected_results() -> bool:
    """Rerun the installed tests with a single false return at a known contact."""
    from unittest.mock import patch
    import test_recovery as tests

    inverse = tests.demo.recover_three_byte
    original = tests.decimal_check.compatible_populations
    recover = tests.decimal_check.recover_contributors
    columns = tests.decimal_check.column_carries
    retime = tests.timing.retime_window8
    observed = []

    recover_window = tests.continuum.recover_window

    def align_without_evidence(m, k, total, other, second):
        if (m, k, total, other, second) == (7, 1, 1, 2, 30):
            observed.append("width two")
            second //= 10
        return recover_window(m, k, total, other, second)

    tiers = tests.continuum.independent_tiers

    def drop_nonzero(base, modulus, reports):
        if (base, modulus) == (10, 7) and tuple(reports) == tuple(enumerate((4,2,1,1,2,4),1)):
            observed.append("width two omitted")
            reports = reports[:1] + reports[2:]
        return tiers(base, modulus, reports)

    continuation = tests.continuum.digit_continuation

    def reverse_phase(base, lower):
        image = continuation(base, lower)
        if (base, lower) == (10, 7):
            observed.append("reversed six-cycle")
            return tuple(image.index(i) for i in range(base))
        return image

    def move_crossing(scale, base):
        profile = signed(scale,base)
        if (scale,base)==(53,2):
            observed.append((scale,base))
            profile = dict(profile)
            profile[2],profile[4] = profile[4],profile[2]
        return profile

    signed = tests.decimal_check.substitution_carries
    recover_signed = tests.decimal_check.recover_signed_incidence
    moving = tests.collatz.recover_moving_starts
    polynomial = tests.string.contact_polynomial
    node_order = tests.string.common_node_order
    support = tests.string.support_loads
    release = tests.string.fixed_return
    yielding = tests.string.yielding_support
    junction = tests.string.junction
    elapsed = tests.string.elapsed_record
    contact_law = tests.string.damper_contact
    echo_inverse = tests.string.incident_from_echo
    heated = tests.string.heated_junction
    departure = tests.string.match_departure
    match = tests.string.thermal_match
    gap = tests.string.thermal_gap
    relative = tests.string.relative_forces
    levels = tests.string.reference_levels
    heat_square = tests.string.initial_heat_square

    def forget_orientation(f,g,p,q,*args):
        if f==1 and g==Fraction(-1,2):
            observed.append("reversal")
            g = abs(g)
        return heat_square(f,g,p,q,*args)

    def discard_returns(contacts,edges,zs):
        if edges:
            observed.append("shared returns")
        return levels(contacts,[],zs)

    def demand_level(x,y,zs):
        record = relative(x,y,zs)
        if record["level"] is None and record["mean"]==(1,):
            observed.append("absent midpoint")
            return dict(record,mean=None)
        return record

    def exchange_pulses(r,order):
        pulses = gap(r,order)
        if r==2 and order==10:
            observed.append("heat on arrival")
            return pulses[1::-1]+pulses[2:]
        return pulses

    def accept_cusp(rows,zs,tick):
        if tick==Fraction(1,2) and len(rows)==2 and rows[-1][1]==[(-tick,1)]:
            observed.append("unsigned cusp")
            return (Fraction(1,24),1)
        return match(rows,zs,tick)

    def drop_contact_rate(waves,zs,clock,tick=0):
        if tick == Fraction(1,2):
            observed.append("contact clock")
            return departure(waves,zs,(1,),tick)
        return departure(waves,zs,clock,tick)

    def exchange_branches(rows,zs,start):
        if start == Fraction(1,2) and len(rows)==1:
            observed.append("wrong impedance")
            return heated(rows,list(reversed(zs)),start)
        return heated(rows,zs,start)

    def reverse_shift(rows,z):
        if rows == [(1,(0,0,6,-16,10),(Fraction(1,2),-1))]:
            observed.append("same power")
            return contact_law([(1,rows[0][1],(Fraction(-1,2),1))],z)
        return contact_law(rows,z)

    def discard_match(rows):
        if rows[0][-1] == (Fraction(1,2),-1):
            observed.append("one instant")
            return ((1,None),)
        return echo_inverse(rows)

    def flatten_clock(rows):
        if rows == [(1,(0,1),(Fraction(1,2),1))]:
            observed.append("clock")
            return elapsed([(1,(0,1),(1,))])
        return elapsed(rows)

    def impose_rest(first,second,**params):
        bias, spans = release(first,second,**params)
        if second == [(1,(7,0,-6,16,-10))]:
            observed.append(7)
            return bias, tuple((end,f,(0,)) for end,f,g in spans)
        return bias, spans

    def lose_curvature(*args):
        rows = yielding(*args)
        if len(rows)==1 and rows[0][1]==(1,-2):
            observed.append((1,-2))
            # Keep endpoints, midpoint and integral, change the interior.
            return ((1,(1,-2),(0,1,-5,2)),)
        return rows

    def lose_absorption(inc,zs,d):
        speed,out = junction(inc,zs,d)
        if inc == [(0,0,-6,16,-10)]:
            observed.append(3)
            return (0,),out
        return speed,out
    record_support = tests.string.support_record
    offset_inverse = tests.collatz.recover_odd_offset_starts

    def substitute_offset_starts(incidence,excess,q):
        result = offset_inverse(incidence,excess,q)
        if q==13 and result=={-8:1,-2:1,-6:1}:
            observed.append(q)
            return {-5:1,-11:1,-7:1}
        return result

    def discard_durations(levels,durations):
        bias,marks = record_support(levels,durations)
        if levels==(9,6) and durations==(1,2):
            observed.append(durations)
            return Fraction(sum(levels),len(levels)),marks
        return bias,marks

    def shift_loads(levels):
        answer = support(levels)
        if len(levels)==12 and levels[0]==Fraction(7,4) and answer==(1,0,0,0,1,0,0,0,1,0,0):
            observed.append((1,5,9))
            return answer[-2:] + answer[:-2]
        return answer

    def drop_joint_period(positions):
        if positions == (Fraction(1,2),Fraction(1,3)):
            observed.append(positions)
            return max(node_order((p,)) for p in positions)
        return node_order(positions)

    def lose_sign(modes):
        if tuple(modes)==(0,2,0,-2):
            observed.append(tuple(modes))
            return polynomial(list(map(abs,modes)))
        return polynomial(modes)

    def exchange_starts(incidence,excess):
        result = moving(incidence,excess)
        if result=={1:1,2:1}:
            observed.append((1,2))
            return {~x:c for x,c in result.items()}
        return result

    def reverse_signs(observe,bound):
        record = recover_signed(observe,bound)
        if bound==9 and 5 in record:
            observed.append(bound)
            return {-n:c for n,c in record.items()}
        return record

    def stop_early(inputs,base):
        result = columns(inputs,base)
        if inputs == (1,)*8 and base == 2:
            observed.append(result)
            return (4,0,0,0)
        return result

    def ignore_carry(loads,carry):
        answer = recover(loads,carry)
        if loads == (2,4,4,0,4,4,2,0,0,0) and carry == 4:
            observed.append(carry)
            return (0,0,2,0)
        return answer

    def lose_incidence(k):
        for loads, ways in original(k):
            if k == 2 and loads[0] == loads[6] == 2:
                observed.append((k, loads[0], loads[6]))
                # Keep every load and the number of explanations.
                # Duplicate C+C in place of B+D. Both still add up.
                ways = ((0,0,2,0), (0,0,2,0))
            yield loads, ways

    def delayed_error(arrivals, expected, periods, section):
        from fractions import Fraction
        record = retime(arrivals, expected, periods, section)
        if section == 2 and periods[0] == Fraction(3,2) and periods[1] == Fraction(3,2):
            observed.append(arrivals[0])
            ticks = record["untime_next"]
            record["untime_next"] = (ticks[0]+periods[0],) + ticks[1:]
        return record

    def wrong_scalar(*args):
        cp = inverse(*args)
        if cp == 0xFFFF:
            observed.append(cp)
            return cp - 1
        return cp

    def wrong_tick(arrivals, expected, periods, section):
        record = retime(arrivals, expected, periods, section)
        if section == 15 and record["affected"] == 255 and arrivals[0] < expected[0]:
            observed.append(arrivals[0])
            ticks = record["untime_next"]
            record["untime_next"] = (ticks[0] + 1,) + ticks[1:]
        return record

    import internal_relations_and_registry as laws
    glyphs = laws.glyph_multiplex_rows
    assign = laws.shared_labels
    bounds = laws.thermal_bounds
    import presentation_deck_hamming_instrument as deck
    decode = deck.decode
    observations = deck.deck_observations
    shared = deck.shared_blocks
    sources = deck.shared_sources
    linked = deck.linked_sources
    five = deck.five_reports
    totals = deck.hidden_totals
    cuts = tests.continuum.digit_cuts
    components = tests.continuum.cut_components
    background = tests.continuum.tail_from_cuts
    tail_addend = tests.continuum.tail_addend
    original_step = tests.continuum.digit_continuation
    witnesses = tests.continuum.tail_witnesses
    rotation = tests.continuum.rotation_cut
    message = tests.continuum.tail_message
    neighbor = tests.continuum.three_place_message
    original_candidates = tests.continuum.tail_candidates
    recognize = tests.continuum.recognized_deviations
    conflicts = tests.continuum.recognition_conflicts

    upper = tests.continuum.upper_explanations

    def lose_borrow(base,rise,flag):
        if (base,rise,flag)==(10,5,False):
            observed.append("even rises merged")
            return upper(base,rise,True)
        return upper(base,rise,flag)

    def sever_window(*args,**kwargs):
        windows = kwargs["windows"]
        if windows[-1] == {5:0,6:0}:
            observed.append("cut five disconnected")
            kwargs["windows"] = windows[:-1]+({6:0},)
        return witnesses(*args,**kwargs)

    def crop_start(b,r,**kwargs):
        if kwargs.get("start")==1:
            observed.append("untouched units lost")
            return conflicts(b,r,parity=True)
        return conflicts(b,r,**kwargs)

    def erase_odd_names(b,w,selection):
        if w==(0,1,0):
            observed.append("lost odd identity")
            return tuple(v%2 for v in w)
        return recognize(b,w,selection)

    def insert_zero(b,r,q,prior,after):
        if None in after:
            observed.append("invented reading")
            after = tuple(0 if v is None else v for v in after)
        return original_candidates(b,r,q,prior,after)

    def merge_one(b,w,rule):
        if (b,w,rule)==(10,(1,0,0),"one"):
            observed.append("boundary omission")
            return neighbor(b,(0,9,9),rule)
        return neighbor(b,w,rule)

    def force_bit(b,w,deficit=None):
        if deficit is None and w==(9,9):
            observed.append("premature choice")
            return message(b,w,b)
        return message(b,w,deficit)

    def wrap_tail(b,c,j):
        if (b,c,j)==(10,9,0):
            observed.append("cyclic reduction")
            return rotation(b,0,j)
        return rotation(b,c,j)

    def swap_late_turns(b,m,steps=1):
        actual = original_step(b,m,steps)
        if (b,m)==(12,5) and steps in (9,10):
            if not observed:
                observed.append("late turns")
            swap = (0,2,1,3,4,5,6,7,8,10,9,11)
            return tuple(swap[actual[swap[i]]] for i in range(b))
        return actual

    read_page = Path.read_text
    def alter_page(prefix, old, new):
        def read(path,*args,**kwargs):
            text = read_page(path,*args,**kwargs)
            if path.name.startswith(prefix) and old in text:
                observed.append(prefix)
                return text.replace(old,new,1)
            return text
        return read

    port_inverse = laws.port_explanations
    def unique_scale(*key):
        rows = port_inverse(*key)
        if key==(2,1,2):
            observed.append("false uniqueness")
            return rows[:1]
        return rows

    import implicative_math_engine as incidence
    cells = incidence.mixed_defect_cells
    lookup = incidence.lookup_all_ways
    def lose_second_slash(q,atlas):
        result = lookup(q,atlas)
        if q=="/":
            observed.append("second slash")
            result["positions"]["OP-NORM-SCENE"] = [0]
        return result

    def erase_measured_zero(m,reports):
        if m==10 and reports=={4:0,5:1,6:1}:
            observed.append("measured zero")
            reports = {5:1,6:1}
        return cells(m,reports)

    upper_patterns = tests.continuum.upper_patterns
    def omit_upper_repeat(b,**kwargs):
        result = upper_patterns(b,**kwargs)
        if b==10 and not kwargs:
            observed.append("lost explanation")
            result[4,2] = result[4,2][:1]
        return result

    deficit_rows = tests.continuum.deficit_witnesses
    def lose_leading(*args,**kwargs):
        for row in deficit_rows(*args,**kwargs):
            if row[:3]==((2,2,8,1),9,838):
                observed.append("leading one")
                continue
            yield row

    def relax_deficit(*args,**kwargs):
        if kwargs.get("fixed_deficit")==1115:
            observed.append("ceiling")
            kwargs["max_deficit"] = kwargs.pop("fixed_deficit")
        return conflicts(*args,**kwargs)

    def invent_joint_turn(b,m,steps=1):
        if (b,m,steps)==(12,5,1):
            if not observed:
                observed.append("independent turns")
            return tuple(reversed(range(b)))
        return original_step(b,m,steps)

    def collapse_quarter(b,m,steps=1):
        if (b,m,steps)==(10,6,1):
            observed.append("shared expansion")
            return original_step(b,4,steps)
        return original_step(b,m,steps)

    def impose_zero(b,prefix,tail,level=0):
        if (b,prefix,tail)==(10,(2,4),9):
            observed.append("wrong reference")
            tail = 0
        return cuts(b,prefix,tail,level)

    sparse_bit = tests.continuum.sparse_tail_bit

    def impose_parity(b,w):
        if (b,w)==(8,4):
            observed.append("decimal parity at eight")
            return w%2
        return sparse_bit(b,w)

    def lose_unmarked(b,r,q,before,after):
        answers = original_candidates(b,r,q,before,after)
        if (b,r,q,before)==(10,1,123456789,None):
            observed.append("lost unmarked alternative")
            return answers[:1]
        return answers

    def assume_complement(b,m,steps=1):
        if (b,m,steps)==(10,7,3):
            observed.append("outside seventh")
            return tuple(reversed(range(10)))
        return original_step(b,m,steps)

    def lose_window(*args, **kwargs):
        observed.append("lost window")
        kwargs["windows"] = kwargs["windows"][:1]
        return witnesses(*args,**kwargs)

    def demand_input(b,r=0,*,original=True):
        if not original:
            observed.append("extra input")
        return tail_addend(b,r)

    def assume_constant(b, early=0):
        if early:
            observed.append("early addition")
        return tail_addend(b)

    def miss_carry(b, here, following):
        result = background(b, here, following)
        if b == 10 and result == 9:
            observed.append("unending carry")
            return 0
        return result

    def drop_return(b, places, windows):
        if b == 10 and places == "ABC" and windows.get("CA") == ("CA",(8,9,0)):
            observed.append("open triangle")
            windows = {k:v for k,v in windows.items() if k != "CA"}
        return components(b, places, windows)

    def force_two_places(m, reports, *, places=2):
        if places == 3:
            observed.append("wrong number of places")
            return totals(m,reports)
        return totals(m,reports,places=places)

    def skip_zero(m, reports):
        if (m,reports) == (10,[(0,1),(1,0)]):
            observed.append("zero diagonal")
            reports = reports[:1]
        return totals(m,reports)

    def forget_tail(b, digits, tail, level=0):
        if (b,digits,tail) == (10,(0,1,2),9):
            observed.append("negative decimal")
            tail = 0
        return cuts(b,digits,tail,level)

    def reverse_hidden_agreement():
        # Both check results change together. Every visible count and B at 78 survive.
        observed.append("both checks inverted")
        for addresses, marks, (p, q) in five():
            yield addresses, marks, (1-p, 1-q)

    import nonabelian_gauge_holonomy_and_cographic_faults as graph
    transport = graph.diamond_transport
    relations = deck.surviving_parities

    def first_route(row, mul, inv):
        value, votes = transport(row, mul, inv)
        if row == (8,7,7,3,4):
            observed.append("moved fault")
            value = votes[0]
        return value, votes

    def uncorrected(received):
        out = relations(received)
        if received == (None,1,0,0,0,1,0):
            observed.append("erased label")
            out[frozenset((4,5))] = 0
        return out

    def drop_indirect_link(index, reports, links):
        if links == ["ab", "bc"]:
            observed.append("indirect connection")
            links = ["ab"]
        return linked(index, reports, links)

    def cross_sources(index, reports):
        result = sources(index, reports)
        if reports.keys() == {"a", "b", "c"} and result.get("mod8", {}).get("c") == {70}:
            observed.append("modulus at c")
            # Preserve each local possibility and the number of assignments.
            result["mod8"]["c"], result["mod9"]["c"] = result["mod9"]["c"], result["mod8"]["c"]
        return result

    def exchange_addresses(columns):
        blocks = shared(columns)
        # Exchange 64 and 65. Even the number and size of every class survive.
        observed.append("WHERE membership")
        blocks[frozenset(("WHERE",))] = {
            frozenset({64:65,65:64}.get(i,i) for i in group)
            for group in blocks[frozenset(("WHERE",))]}
        return blocks

    def move_tie(*, expanded=False):
        data = observations(expanded=expanded)
        if not expanded:
            observed.append("same 71 classes")
            data["NOT"] = tuple(54 if i==68 else i for i in range(72))
        return data

    def swap(common, delta, label, *, coded=False):
        if coded and common == 0 and delta == 120 and label == 1:
            observed.append("four differences")
            label = 0
        return decode(common, delta, label, coded=coded)

    def collide(rows):
        if rows == (("a", 1), ("b", 2), ("a", 2), ("b", 1)):
            observed.append("two colors")
            return (0, 1, 0, 1)
        return assign(rows)

    def omit_route(labels, contacts, measured):
        if labels == 'abcd' and contacts[0][0] == 'ab' and contacts[3][-1] == Fraction(1,7):
            observed.append("indirect contact")
            contacts = tuple(row for row in contacts if row[0] != 'dc')
        return bounds(labels, contacts, measured)

    def lose_repeated_glyph(extra_occurrences=()):
        rows = glyphs(extra_occurrences)
        if extra_occurrences == (("S", 83, "LAT-S", "Latin", "upper", "S"),):
            observed.append(rows[-1][0])
            return rows[:-1]
        return rows

    signed_tomo = tests.cal_tomo.steiner_s348_signed_flag_tomography
    mobius_regimes = tests.proj_mobius.mobius_compensated_cumulant_regimes

    def erase_flag_chirality(xs, *, preserve_chirality=True):
        if tuple(xs) == (-73, -63, -51, -33, 27, 57, 63, 73) and preserve_chirality:
            observed.append("flag chirality")
            return signed_tomo(xs, preserve_chirality=False)
        return signed_tomo(xs, preserve_chirality=preserve_chirality)

    def ignore_odd_cocycle_sign(xs, pole=None, *, preserve_cocycle_sign=True):
        if pole == Fraction(68) and preserve_cocycle_sign:
            observed.append("odd-split cocycle")
            return mobius_regimes(xs, pole=pole, preserve_cocycle_sign=False)
        return mobius_regimes(xs, pole=pole, preserve_cocycle_sign=preserve_cocycle_sign)

    from fractions import Fraction
    for case, module, name, fault, contact, reason in (
        ("test_diamond_relation", graph, "diamond_transport", first_route,
         "moved fault", "rise with moving heights"),
        ("test_erased_relations", deck, "surviving_parities", uncorrected,
         "erased label", "corrected relation at erased label 1"),
        ("test_five_reports", deck, "five_reports", reverse_hidden_agreement,
         "both checks inverted", "wrong joint choices at the unchanged addresses"),
        ("test_hidden_totals", deck, "hidden_totals", skip_zero,
         "zero diagonal", "measured zero at adjacent shift"),
        ("test_digit_lengths", deck, "hidden_totals", force_two_places,
         "wrong number of places", "decimal triple has rival seven"),
        ("test_digit_cuts", tests.continuum, "digit_cuts", forget_tail,
         "negative decimal", "signed decimal tail lost"),
        ("test_constant_backgrounds", tests.continuum, "tail_from_cuts", miss_carry,
         "unending carry", "wrong constant background at the two cuts"),
        ("test_early_addition", tests.continuum, "tail_addend", assume_constant,
         "early addition", "wrong one-place addition"),
        ("test_named_odds", tests.continuum, "recognized_deviations", erase_odd_names,
         "lost odd identity", "one keeps its name"),
        ("test_upper_windows", tests.continuum, "upper_explanations", lose_borrow,
         "even rises merged", "even second rise two retains the borrow"),
        ("test_upper_windows", tests.continuum, "tail_witnesses", sever_window,
         "cut five disconnected", "shared cut five distinguishes the starts"),
        ("test_recognition_windows", tests.continuum, "recognition_conflicts", crop_start,
         "untouched units lost", "untouched units exclude both parity ties"),
        ("test_lost_interior", tests.continuum, "tail_candidates", insert_zero,
         "invented reading", "missing cut permits both backgrounds at five"),
        ("test_boundary_neighbors", tests.continuum, "three_place_message", merge_one,
         "boundary omission", "001 versus 990"),
        ("test_shared_message", tests.continuum, "tail_message", force_bit,
         "premature choice", "a common message needs three symbols"),
        ("test_rotation_windows", tests.continuum, "rotation_cut", wrap_tail,
         "cyclic reduction", "nines continue past the block"),
        ("test_output_only", tests.continuum, "tail_addend", demand_input,
         "extra input", "one more unit replaces original"),
        ("test_sparse_windows", tests.continuum, "tail_witnesses", lose_window,
         "lost window", "shared occurrence at cut one"),
        ("test_sparse_windows", tests.continuum, "sparse_tail_bit", impose_parity,
         "decimal parity at eight", "base eight must separate zero and four"),
        ("test_shift_placements", incidence, "mixed_defect_cells", erase_measured_zero,
         "measured zero", "zero at shift four excludes the translated assignment"),
        ("test_symbol_placements", incidence, "lookup_all_ways", lose_second_slash,
         "second slash", "second slash lost inside one role"),
        ("test_port_records", laws, "port_explanations", unique_scale,
         "false uniqueness", "missing port explanation"),
        ("test_port_records", Path, "read_text",
         alter_page("OP_04","48 | 40 | 4 | 0","48 | 48 | 0 | 0"),
         "OP_04","wrong allocation by zero axis"),
        ("test_port_records", Path, "read_text",
         alter_page("OP_04","16 stand alone","24 stand alone"),
         "OP_04","wrong scale answer"),
        ("test_port_records", Path, "read_text",
         alter_page("OP_13","(25/73, 48/73)","(26/74, 48/74)"),
         "OP_13","missing intermediate normalization"),
        ("test_upper_access", tests.continuum, "upper_patterns", omit_upper_repeat,
         "lost explanation", "upper incidence including repeats"),
        ("test_deficit_placements", tests.continuum, "deficit_witnesses", lose_leading,
         "leading one", "wrong position of restored borrow"),
        ("test_deficit_placements", Path, "read_text",
         alter_page("00_NUMERAL_PHASE","| 8558 | 2252 |","| 2252 | 8558 |"),
         "00_NUMERAL_PHASE", "wrong word placement in published table"),
        ("test_window_labels", tests.continuum, "recognition_conflicts", relax_deficit,
         "ceiling","fixed deficit confused with ceiling"),
        ("test_continuation_agreement", tests.continuum, "digit_continuation", swap_late_turns,
         "late turns","misplaced complementary turns"),
        ("test_continuation_agreement", tests.continuum, "digit_continuation", assume_complement,
         "outside seventh", "fixed decimal exceptions"),
        ("test_continuation_agreement", tests.continuum, "digit_continuation", invent_joint_turn,
         "independent turns", "no simultaneous turn at twelve"),
        ("test_continuation_agreement", tests.continuum, "digit_continuation", collapse_quarter,
         "shared expansion", "quarter has two continuations"),
        ("test_continuation_agreement", tests.continuum, "digit_cuts", impose_zero,
         "wrong reference", "unchanged two acquires the difference"),
        ("test_output_only", tests.continuum, "tail_candidates", lose_unmarked,
         "lost unmarked alternative", "both unmarked backgrounds"),
        ("test_common_windows", tests.continuum, "cut_components", drop_return,
         "open triangle", "incompatible return counted as a solution"),
        ("test_shared_sources", deck, "shared_sources", cross_sources,
         "modulus at c", "misplaced address under the common modulus"),
        ("test_shared_sources", deck, "linked_sources", drop_indirect_link,
         "indirect connection", "wrong joint choices under ['ab', 'bc']"),
        ("test_deck_incidence", deck, "shared_blocks", exchange_addresses,
         "WHERE membership", "wrong addresses under ('WHERE',)"),
        ("test_deck_incidence", deck, "deck_observations", move_tie,
         "same 71 classes", "misplaced NOT tie"),
        ("test_assignment_counts", deck, "decode", swap,
         "four differences", "wrong owners at XOR 120 AND 0"),
        ("test_shared_labels", laws, "shared_labels", collide,
         "two colors", "ambiguous decoding in column 1"),
        ("test_thermal_bounds", laws, "thermal_bounds", omit_route,
         "indirect contact", "alternate path at t=1/7, bridge=1/7"),
        ("test_current_inventory", laws, "glyph_multiplex_rows", lose_repeated_glyph,
         ("S", 83, "occurrence", 1), "lost the repeated S"),
        ("test_compatible_references", tests.string, "initial_heat_square",
         forget_orientation, "reversal", "reversal across heating"),
        ("test_compatible_references", tests.string, "reference_levels",
         discard_returns, "shared returns", "return directions fix both levels"),
        ("test_heated_contact", tests.string, "relative_forces",
         demand_level, "absent midpoint", "no observed midpoint"),
        ("test_heated_contact", tests.string, "thermal_gap",
         exchange_pulses, "heat on arrival", "heat at each pulse r=2 order=10"),
        ("test_heated_contact", tests.string, "thermal_match",
         accept_cusp, "unsigned cusp", "incompatible velocity at equal power"),
        ("test_heated_contact", tests.string, "match_departure",
         drop_contact_rate, "contact clock", "signed departure on the contact clock"),
        ("test_heated_contact", tests.string, "heated_junction",
         exchange_branches, "wrong impedance", "heat from simultaneous waves"),
        ("test_changing_damping", tests.string, "damper_contact",
         reverse_shift, "same power", "signed shift despite equal power"),
        ("test_changing_damping", tests.string, "incident_from_echo",
         discard_match, "one instant", "isolated match still recovers pulse"),
        ("test_yielding", tests.string, "elapsed_record",
         flatten_clock, "clock", "elapsed time inside a span"),
        ("test_release", tests.string, "fixed_return",
         impose_rest, 7, "velocity inside silent transit"),
        ("test_yielding", tests.string, "yielding_support",
         lose_curvature, (1,-2), "force within support motion"),
        ("test_yielding", tests.string, "junction",
         lose_absorption, 3, "absorbed pulse at the contact"),
        ("test_string_contacts", tests.string, "support_record",
         discard_durations, (1,2), "duration weighted calibration"),
        ("test_string_contacts", tests.string, "support_loads",
         shift_loads, (1,5,9), "force at each original mark"),
        ("test_string_contacts", tests.string, "common_node_order",
         drop_joint_period, (Fraction(1,2),Fraction(1,3)), "joint null at sixth mode"),
        ("test_offset_incidence", tests.collatz, "recover_odd_offset_starts",
         substitute_offset_starts, 13, "offset incidence at the original integers"),
        ("test_string_contacts", tests.string, "contact_polynomial",
         lose_sign, (0,2,0,-2), "locations from signed amplitudes"),
        ("test_unordered_steps", tests.collatz, "recover_moving_starts",
         exchange_starts, (1,2), "unordered starts from crossings and carries"),
        ("test_signed_incidence", tests.decimal_check, "recover_signed_incidence",
         reverse_signs, 9, "signed incidences at shared boundaries"),
        ("test_signed_substitution", tests.decimal_check, "substitution_carries",
         move_crossing, (53,2), "misplaced change at scale 53 base 2"),
        ("test_vacancy_and_carry", tests.decimal_check, "column_carries",
         stop_early, (4,2,1,0), "propagated carry at eight"),
        ("test_carry_context", tests.decimal_check, "recover_contributors",
         ignore_carry, 4, "carry inversion k=2 inputs=(1, 3)"),
        ("test_window_pyramid", tests.continuum, "recover_window",
         align_without_evidence, "width two", "misaligned tier silently repaired"),
        ("test_independent_tiers", tests.continuum, "independent_tiers",
         drop_nonzero, "width two omitted", "all six widths observed nonzero"),
        ("test_shared_numeral_phase", tests.continuum, "digit_continuation",
         reverse_phase, "reversed six-cycle", "phase reports differ from the numeral atlas"),
        ("test_joint_vacancies", tests.decimal_check, "compatible_populations",
         lose_incidence, (2,2,2), "wrong contributors k=2 at 2,2"),
        ("test_relative_dilation", tests.timing, "retime_window8", delayed_error, 9/4,
         "continuation scale=1/2 period=2 event=2"),
        ("test_actual_calls", tests.demo, "recover_three_byte", wrong_scalar, 65535,
         "incorrect inverse at"),
        ("test_signed_arrivals", tests.timing, "retime_window8", wrong_tick, 99,
         "wrong schedule or evidence at mask=255, section=15, direction=-1"),
        ("test_cumulant_inclusion_chirality_and_projective_inversion",
         tests.cal_tomo, "steiner_s348_signed_flag_tomography", erase_flag_chirality,
         "flag chirality", "signed flag chirality erased"),
        ("test_cumulant_inclusion_chirality_and_projective_inversion",
         tests.proj_mobius, "mobius_compensated_cumulant_regimes", ignore_odd_cocycle_sign,
         "odd-split cocycle", "odd-pole cocycle sign reversal lost"),
    ):
        observed.clear()
        with patch.object(module, name, fault):
            if not rejects(tests.Recovery(case), reason, observed, contact):
                return False
    return True


def require_figure_failures() -> bool:
    """Challenge the receiving tests at their actual points of use."""
    from unittest.mock import patch
    import test_public_api_and_packaging as api
    import test_suite as tests
    import run_benchmarks as bm

    parse = tests.ET.parse
    case = "test_benchmark_figure_preserves_epoch_and_alternative_faults"
    check = tests.TestCosmicPatternCore
    decode = api.cosmic_pattern.cographic_sparse_fault_decode
    hits = []

    def cheapest_only(n, sides, report, limit):
        result = decode(n, sides, report, limit)
        if n == 3 and limit == 2:
            hits.append(tuple(report))
            result["certified_exact_vertices"] = result["minimum_exact_vertices"]
        return result

    with patch.object(api.cosmic_pattern, "cographic_sparse_fault_decode", cheapest_only):
        if not rejects(api.TestPublicApiAndGitHubStandards("test_core_library_calls"),
                       "free height certified", hits, (0, 0, 0)):
            return False

    turn = api.cosmic_pattern.shared_half_turn
    hits = []

    def invented_repair(paths, weight):
        cost, steps = turn(paths, weight)
        if (paths, weight) == (2, 2):
            hits.append((paths, weight))
            steps = turn(2, 1)[1]
        return cost, steps

    with patch.object(api.cosmic_pattern, "shared_half_turn", invented_repair):
        if not rejects(api.TestPublicApiAndGitHubStandards("test_core_library_calls"),
                       "unattainable half-turn cost", hits, (2, 2)):
            return False

    trips = bm.survey_return
    hits = []

    def change_device(report, back, again=None):
        result = trips(report, back, again)
        if again is None and back == -7:
            hits.append(back)
            # Keep both heights but give the shared device the wrong offset.
            return tuple(t._replace(offset=3) if t.device == "shared" else t for t in result)
        return result

    with patch.object(bm, "survey_return", change_device):
        if not rejects(check("test_diamond_measurements"), "lost equipment history", hits, -7):
            return False

    histories = bm.Repair.transcripts
    pair = ((0, 3), (1, 2))
    hits = []

    def reassign(repair, probes, *, assignment):
        # The sets for each line survive this exchange. Only a comparison
        # of simultaneous readings can detect the substituted equipment.
        if assignment == "same" and probes == pair:
            if repair.heights[3] == 10:
                hits.append(pair)
            assignment = "distinct"
        return histories(repair, probes, assignment=assignment)

    with patch.object(bm.Repair, "transcripts", reassign):
        if not rejects(check("test_diamond_measurements"), "joint calibration", hits, pair):
            return False

    read_text = Path.read_text
    guide = DOSSIERS_ROOT / "assets" / "README.md"
    hits = []

    def mixed_row(path, *args, **kwargs):
        text = read_text(path, *args, **kwargs)
        if path == guide:
            hits.append(path)
            return text.replace("| 0, 8, 12, 15 |", "| 0, 3, 12, 15 |")
        return text

    with patch.object(Path, "read_text", mixed_row):
        if not rejects(check(case), "incorrect text alternative", hits, guide):
            return False

    def change(root, reason):
        original, moved = root.findall("{*}g[@class='survey']")
        if reason == "wrong calibration verdict":
            # A plausible false result leaves both complete plots untouched.
            original.findall("{*}text")[-2].text = "Calibrated rise 13 = 7 → site 3 must be 15."
        elif reason == "missing complete repair":
            moved.remove(moved.findall("{*}text")[2])
        elif reason == "incorrect joint heights":
            moved.findall("{*}text")[1].text = "Fix 01 to 3 · heights (0, 3, 12, 10) · rise 13 = 7"
        elif reason == "wrong spoken survey":
            desc = root.find("{*}desc")
            desc.text = desc.text.replace("must be 10 or 15.", "must be 10.")
        elif reason == "wrong dashed line":
            plot = root.findall("{*}g[@class='diamond']")[1]
            dashed, = plot.findall("{*}line[@stroke-dasharray]")
            plot.findall("{*}line")[0].set("stroke-dasharray", dashed.attrib.pop("stroke-dasharray"))
        elif reason == "misplaced epoch":
            band, = root.findall("{*}rect[@fill-opacity='0.5']")
            band.set("x", str(float(band.get("x")) + float(band.get("width"))))
        elif reason == "wrong cutoff crossings":
            _, spike = root.findall("{*}polyline")
            pts = spike.get("points").split()
            pts[31] = pts[31].split(",")[0] + "," + pts[30].split(",")[1]
            spike.set("points", " ".join(pts))

    for suffix in (".svg", "_light.svg"):
        target = DOSSIERS_ROOT / "assets" / ("benchmark_dominance_and_phase" + suffix)
        for reason in ("wrong calibration verdict", "missing complete repair", "incorrect joint heights",
                       "wrong spoken survey", "wrong dashed line", "misplaced epoch", "wrong cutoff crossings"):
            hits = []

            def altered(path):
                tree = parse(path)
                if path == target:
                    change(tree.getroot(), reason)
                    hits.append(path)
                return tree

            # An empty body, a skip or an exception elsewhere cannot expose
            # this fault. Only the expected assertion in the affected file can.
            with patch.object(tests.ET, "parse", altered):
                if not rejects(check(case), reason, hits, target):
                    return False
    return True


def shadowed_tests(source):
    """Python replaces an earlier method of the same name before discovery."""
    for node in ast.walk(ast.parse(source)):
        if isinstance(node,(ast.Module,ast.ClassDef)):
            seen = {}
            for item in node.body:
                if (isinstance(item,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef))
                        and (isinstance(item,ast.ClassDef) or item.name.startswith("test"))):
                    if item.name in seen:
                        yield item.name,seen[item.name],item.lineno
                    seen[item.name] = item.lineno


def verify_unit_evidence() -> bool:
    """Require actual successful executions. A missing or skipped test cannot count."""
    required = {
        "test_recovery.Recovery.test_actual_calls",
        "test_recovery.Recovery.test_joint_vacancies",
        "test_recovery.Recovery.test_window_pyramid",
        "test_recovery.Recovery.test_independent_tiers",
        "test_recovery.Recovery.test_shared_numeral_phase",
        "test_recovery.Recovery.test_carry_context",
        "test_recovery.Recovery.test_vacancy_and_carry",
        "test_recovery.Recovery.test_signed_substitution",
        "test_recovery.Recovery.test_signed_incidence",
        "test_recovery.Recovery.test_unordered_steps",
        "test_recovery.Recovery.test_string_contacts",
        "test_recovery.Recovery.test_release",
        "test_recovery.Recovery.test_yielding",
        "test_recovery.Recovery.test_changing_damping",
        "test_recovery.Recovery.test_heated_contact",
        "test_recovery.Recovery.test_compatible_references",
        "test_recovery.Recovery.test_current_inventory",
        "test_recovery.Recovery.test_shared_labels",
        "test_recovery.Recovery.test_assignment_counts",
        "test_recovery.Recovery.test_deck_incidence",
        "test_recovery.Recovery.test_shared_sources",
        "test_recovery.Recovery.test_five_reports",
        "test_recovery.Recovery.test_hidden_totals",
        "test_recovery.Recovery.test_digit_lengths",
        "test_recovery.Recovery.test_digit_cuts",
        "test_recovery.Recovery.test_constant_backgrounds",
        "test_recovery.Recovery.test_early_addition",
        "test_recovery.Recovery.test_output_only",
        "test_recovery.Recovery.test_rotation_windows",
        "test_recovery.Recovery.test_shared_message",
        "test_recovery.Recovery.test_boundary_neighbors",
        "test_recovery.Recovery.test_lost_interior",
        "test_recovery.Recovery.test_named_odds",
        "test_recovery.Recovery.test_upper_windows",
        "test_recovery.Recovery.test_recognition_windows",
        "test_recovery.Recovery.test_sparse_windows",
        "test_recovery.Recovery.test_continuation_agreement",
        "test_recovery.Recovery.test_operator_roles",
        "test_recovery.Recovery.test_symbol_placements",
        "test_recovery.Recovery.test_port_records",
        "test_recovery.Recovery.test_shift_placements",
        "test_recovery.Recovery.test_minimal_reading_covers",
        "test_recovery.Recovery.test_actual_joint_interaction",
        "test_recovery.Recovery.test_geometric_occupation",
        "test_recovery.Recovery.test_upper_access",
        "test_recovery.Recovery.test_deficit_placements",
        "test_recovery.Recovery.test_window_labels",
        "test_recovery.Recovery.test_common_windows",
        "test_recovery.Recovery.test_diamond_relation",
        "test_recovery.Recovery.test_erased_relations",
        "test_recovery.Recovery.test_thermal_bounds",
        "test_recovery.Recovery.test_offset_incidence",
        "test_recovery.Recovery.test_false_successes",
        "test_recovery.Recovery.test_boundary",
        "test_recovery.Recovery.test_bit_omissions",
        "test_recovery.Recovery.test_signed_arrivals",
        "test_recovery.Recovery.test_relative_dilation",
        "test_recovery.Recovery.test_cumulant_inclusion_chirality_and_projective_inversion",
        "test_recovery.Recovery.test_stationary_clock",
        "test_recovery.Recovery.test_published_port_examples",
        "test_recovery.Recovery.test_scene_parity_and_unequal_rates",
        "test_recovery.Recovery.test_shared_thermal_conditions",
        "test_public_api_and_packaging.TestPublicApiAndGitHubStandards.test_concepts_index_lists_each_authored_guide_once",
        "test_public_api_and_packaging.TestPublicApiAndGitHubStandards.test_encoded_displacement_range",
        "test_public_api_and_packaging.TestPublicApiAndGitHubStandards.test_public_api_exports_and_doctests",
        "test_public_api_and_packaging.TestPublicApiAndGitHubStandards.test_memory_response_through_a_gap",
        "test_public_api_and_packaging.TestPublicApiAndGitHubStandards.test_core_library_calls",
        "test_public_api_and_packaging.TestPublicApiAndGitHubStandards.test_github_community_and_joss_files_present",
        "test_suite.TestCosmicPatternCore.test_decentered_dual_planes_and_orbit_character",
        "test_suite.TestCosmicPatternCore.test_seven_port_conservation_arbitrage_and_port_uniformity",
        "test_suite.TestCosmicPatternCore.test_cumulant_inclusion_chirality_and_mobius_regimes",
        "test_suite.TestCosmicPatternCore.test_rectangular_bbp_spike_and_dual_plane_fd_sieve",
        "test_suite.TestCosmicPatternCore.test_prime_constants_dedekind_splitting_and_euler_peeling",
        "test_suite.TestCosmicPatternCore.test_collatz_structural_determination_and_hamming_instrument",
        "test_suite.TestCosmicPatternCore.test_quick_ten_domain_benchmarks",
        "test_suite.TestCosmicPatternCore.test_svg_visual_assets_in_sync",
        "test_suite.TestCosmicPatternCore.test_hydrogen_five_class_tessellation_and_spectroscopy",
        "test_suite.TestCosmicPatternCore.test_benchmark_figure_preserves_epoch_and_alternative_faults",
        "test_suite.TestCosmicPatternCore.test_diamond_measurements",
        "test_suite.TestCosmicPatternCore.test_verification_requires_assertions",
        "test_suite.TestCosmicPatternCore.test_published_examples",
    }
    passed = set()

    class Evidence(unittest.TextTestResult):
        def addSuccess(self, test):
            passed.add(test.id())
            super().addSuccess(test)

    for path in (DOSSIERS_ROOT/"tests").rglob("test*.py"):
        for name,first,last in shadowed_tests(path.read_bytes()):
            print(f"{path}:{last} shadows {name} at line {first}",file=sys.stderr)
            return False
    suite = unittest.TestLoader().discover(str(DOSSIERS_ROOT / "tests"))
    result = unittest.TextTestRunner(resultclass=Evidence).run(suite)
    missing = required - passed
    if missing:
        print("Required tests without success:", *sorted(missing), sep="\n", file=sys.stderr)
    # Retain a roster independent of discovery. Deleting a test also deletes
    # it from discovery, and a named success can still have an empty body.
    return (result.wasSuccessful() and not missing and require_figure_failures()
            and require_rejected_results())


def elapsed(start_ns):
    ns = time.perf_counter_ns() - start_ns
    whole, part = divmod(ns, 1_000_000)
    return {"elapsed_ns": ns, "elapsed_ms": f"{whole}.{part:06d}"}


def run_standalone_per_file_gate(demos_dir: Path, clean_env: Optional[Dict[str, str]] = None) -> Dict[str, object]:
    """E6: Copy every demonstrator .py file alone into an empty tempdir and run it with zero sibling files."""
    t0 = time.perf_counter_ns()
    if clean_env is None:
        clean_env = {
            k: v
            for k, v in os.environ.items()
            if not k.startswith("RX_") and k not in {"PYTHONPATH", "OEIS_SRC", "RUBICON_ROOT"}
        }
        clean_env["PYTHONDONTWRITEBYTECODE"] = "1"
    demo_files = sorted(
        p for p in demos_dir.glob("*.py") if p.is_file() and p.name not in {"run_all.py", "__init__.py"}
    )
    expected = set(runpy.run_path(str(demos_dir / "run_all.py"))["required_demonstrators"]())
    found = {p.name for p in demo_files}

    def _run_one(src_path: Path) -> Dict[str, object]:
        s_t0 = time.perf_counter_ns()
        with tempfile.TemporaryDirectory(prefix=f"cosmic_solo_{src_path.stem[:12]}_") as solo_tmp:
            solo_dir = Path(solo_tmp).resolve()
            solo_file = solo_dir / src_path.name
            shutil.copy2(src_path, solo_file)
            proc = subprocess.run(
                [sys.executable, "-B", "-W", "error", str(solo_file)],
                cwd=str(solo_dir),
                env=clean_env,
                capture_output=True,
                text=True,
                check=False,
            )
            silent = proc.returncode == 0 and not proc.stdout.strip()
            return {
                "script": src_path.name,
                "returncode": 1 if silent else proc.returncode,
                **elapsed(s_t0),
                "error_tail": "No demonstration output" if silent else (proc.stderr or proc.stdout)[-400:] if proc.returncode != 0 else "",
            }

    workers = max(1, min(len(demo_files), os.cpu_count() or 4))
    with ThreadPoolExecutor(max_workers=workers) as ex:
        results = list(ex.map(_run_one, demo_files))

    passed = sum(1 for r in results if r["returncode"] == 0)
    failures = [r for r in results if r["returncode"] != 0]
    for name in sorted(expected ^ found):
        failures.append({"script": name, "returncode": 1,
                         "error_tail": "missing" if name in expected else "unexpected"})
    return {
        "status": "PASS" if len(expected) == 21 and not failures else "FAIL",
        "total_standalone_scripts": len(demo_files),
        "passed_standalone_scripts": passed,
        "failures": failures,
        **elapsed(t0),
    }


REBUILT_PAGES = (
    "FIELDS/03_ARITHMETIC/LAT_P_DOSSIER.md",
    "NUMERALS/NUM_11_REPTEND_CARRY_AND_RADIX_DILATION_DOSSIER.md",
    "OPERATORS/OP_02_MINUS_SUB_DIFF_DOSSIER.md",
    "OPERATORS/OP_20_UNDERSCORE_BLANK_AND_SUBSCRIPT_SUPERSCRIPT_DOSSIER.md",
    "PRESENTATION/PRES_06_FIVE_MASKED_BIASES_DECONVOLUTION_DOSSIER.md",
    "PRESENTATION/PRES_16_EXCLUSION_AND_ALIASING_NOT_NT_DOSSIER.md",
    "OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md",
    "CONCEPTS/H_INCIDENCE_PAIR_RECONSTRUCTION_MIXED_DEFECT_AND_AMBIGUITY_BOUNDARY_DOSSIER.md",
    "OPERATORS/OP_04_STAR_MULT_CONVOLVE_DOSSIER.md",
    "OPERATORS/OP_13_DOUBLE_SLASH_SCENE_NORM_DOSSIER.md",
    "NUMERALS/00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md",
    "PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md",
    "PRESENTATION/PRES_15_RELATION_AND_COINCIDENCE_WITH_AND_DOSSIER.md",
    "PRESENTATION/PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md",
    "FIELDS/06_DESCRIPTION/GR_18_SIGMA_DOSSIER.md",
    "FIELDS/02_LOGIC_AND_COMPOSITION/GR_07_ETA_DOSSIER.md",
    "FIELDS/03_ARITHMETIC/LAT_Q_DOSSIER.md",
    "CONCEPTS/SCENE_DOSSIER.md",
    "RESIDUAL/RESIDUAL_DOSSIER.md",
    "CONCEPTS/PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md",
    "PRESENTATION/PRESENTATION_DOSSIER.md",
    "FIELDS/08_PHYSICS/GR_11_LAMBDA_DOSSIER.md",
    "ALPHABET_DOSSIER_INDEX.md",
    "CROSS_DOSSIER_SYNTHESIS_AND_EVOLUTION_LEDGER.md",
)


def record_passages(root):
    """Keep each comparison at its own page, including missing lines."""
    blocks = {}
    groups = (("- **Null-Place Structure & 4-Cell",),
              ("- **Directional Determination (",),
              ("- **Shared record**", "- **Shared occurrence**"),
              ("- **Occurrences**", "- **Change of description**"))
    for path in root.rglob("*.md"):
        lines = path.read_text(encoding="utf-8").splitlines()
        values = tuple(tuple(s for s in lines if s.startswith(prefix)) for prefix in groups)
        if any(values):
            blocks[path.relative_to(root)] = values
    return blocks


def check_living_dossiers(root, env):
    """Verify the living character dossiers directly on disk without regeneration."""
    start = time.perf_counter_ns()
    failures = []
    for path in REBUILT_PAGES:
        expected = root / path
        if not expected.is_file() or not expected.stat().st_size:
            failures.append(f"missing shipped page {path}")
    supplied = record_passages(root)
    if len(supplied) != 132:
        failures.append(f"expected 132 comparison passages, found {len(supplied)}")
    for path, groups in sorted(supplied.items()):
        if any(len(lines) != 1 for lines in groups):
            failures.append(f"missing or repeated comparison in {path}")
    for flag in ("--check-inventory", "--self-test"):
        proc = subprocess.run(
            [sys.executable, "-B", "-W", "error", "methodologies/character_registry.py", flag],
            cwd=root, env=env, capture_output=True, text=True,
        )
        if proc.returncode:
            failures.append((proc.stderr or proc.stdout)[-800:])
    return {
        "check": "living_dossiers",
        "returncode": int(bool(failures)),
        "pages": list(REBUILT_PAGES),
        "comparisons": len(supplied),
        **elapsed(start),
        "error_tail": "\n".join(failures),
    }


def run_cleanroom_stranger_export_gate(root: Path = DOSSIERS_ROOT) -> Dict[str, object]:
    """Execute E1..E7 inside an isolated TemporaryDirectory with ambient env stripped."""
    t0 = time.perf_counter_ns()
    tar_bytes, n_archived = _build_clean_tar_bytes(root)
    home_tok = "/" + "Users/"

    e2_junk: List[str] = []
    e3_broken_links: List[str] = []
    e5_outside_ast: List[str] = []
    e4_commands: List[Dict[str, object]] = []
    e6_standalone: Dict[str, object] = {}

    with tempfile.TemporaryDirectory(prefix="cosmic_cleanroom_") as tmpdir:
        exp_root = Path(tmpdir) / "dossiers_export"
        exp_root.mkdir(parents=True, exist_ok=True)
        with tarfile.open(fileobj=io.BytesIO(tar_bytes), mode="r") as tf:
            try:
                tf.extractall(path=str(exp_root), filter="data")
            except TypeError:
                # Python 3.9 compatibility prior to PEP 706 `filter="data"`:
                tf.extractall(path=str(exp_root))

        exp_root_res = exp_root.resolve()

        # E2: Zero bytecode / OS junk
        for p in exp_root_res.rglob("*"):
            if p.name in {".DS_Store", "__pycache__"} or p.suffix in {".pyc", ".pyo"}:
                e2_junk.append(p.relative_to(exp_root_res).as_posix())

        # E3: Relative Markdown & SVG image links resolve strictly inside exp_root_res
        for md_p in sorted(exp_root_res.rglob("*.md")):
            rel_md = md_p.relative_to(exp_root_res).as_posix()
            if rel_md.startswith("TEMPLATE/"):
                continue
            txt = md_p.read_text(encoding="utf-8")
            in_fence = False
            for line in txt.splitlines():
                if line.strip().startswith("```"):
                    in_fence = not in_fence
                    continue
                if in_fence:
                    continue
                raw_targets = [m_lnk.group(1).strip() for m_lnk in _MD_LINK_OR_IMG_RE.finditer(line)]
                raw_targets.extend(m_h.group(1).strip() for m_h in _HTML_SRC_OR_SRCSET_RE.finditer(line))
                for tgt in raw_targets:
                    if tgt.startswith(("http://", "https://", "mailto:", "#")):
                        continue
                    path_part = tgt.split("#", 1)[0].strip()
                    if not path_part:
                        continue
                    resolved = (md_p.parent / path_part).resolve()
                    try:
                        resolved.relative_to(exp_root_res)
                    except ValueError:
                        e3_broken_links.append(f"{rel_md} -> {tgt} (escapes export root)")
                        continue
                    if not resolved.exists():
                        e3_broken_links.append(f"{rel_md} -> {tgt} (missing in export)")

        # E5: AST scan of all exported .py files for home-path literals or static `../` escapes above root
        for py_p in sorted(exp_root_res.rglob("*.py")):
            rel_py = py_p.relative_to(exp_root_res).as_posix()
            src = py_p.read_text(encoding="utf-8")
            if home_tok in src:
                e5_outside_ast.append(f"{rel_py}: contains local home token")
            tree = ast.parse(src, filename=rel_py)
            for node in ast.walk(tree):
                if isinstance(node, ast.Call):
                    fn_name = getattr(node.func, "id", None) or getattr(node.func, "attr", None)
                    if fn_name in {"open", "Path"} and node.args:
                        a0 = node.args[0]
                        if isinstance(a0, ast.Constant) and isinstance(a0.value, str):
                            sv = a0.value
                            if sv.startswith("/") and not sv.startswith("/dev/"):
                                e5_outside_ast.append(f"{rel_py}:{node.lineno}: absolute path {sv!r}")

        # E4 / E7: Strip ambient RX_* and PYTHONPATH, run test/demonstrator/visual/notebook checks in temp dir!
        clean_env = {
            k: v
            for k, v in os.environ.items()
            if not k.startswith("RX_") and k not in {"PYTHONPATH", "OEIS_SRC", "RUBICON_ROOT"}
        }
        clean_env["PYTHONDONTWRITEBYTECODE"] = "1"

        cmds = [
            ("unittest_suite", [sys.executable, "-B", "-W", "error", "methodologies/cleanroom_and_sync_gate.py", "--unit"]),
            ("demonstrators", [sys.executable, "-B", "-W", "error", "demonstrators/run_all.py"]),
            ("visual_svg_sync", [sys.executable, "-B", "-W", "error", "methodologies/generate_visual_assets.py", "--check"]),
            ("notebooks_exec", [sys.executable, "-B", "-W", "error", "methodologies/generate_notebooks.py", "--check"]),
        ]
        for label, cmd in cmds:
            c_t0 = time.perf_counter_ns()
            proc = subprocess.run(
                cmd,
                cwd=str(exp_root_res),
                env=clean_env,
                capture_output=True,
                text=True,
                check=False,
            )
            e4_commands.append({
                "check": label,
                "returncode": proc.returncode,
                **elapsed(c_t0),
                "error_tail": (proc.stderr or proc.stdout)[-400:] if proc.returncode != 0 else "",
            })

        # E6: Per-file standalone execution inside isolated empty temp directories (0 sibling files)
        e6_standalone = run_standalone_per_file_gate(exp_root_res / "demonstrators", clean_env=clean_env)
        e4_commands.append(check_living_dossiers(exp_root_res, clean_env))

    all_cmds_ok = {c["check"] for c in e4_commands} == {
        "unittest_suite", "demonstrators", "visual_svg_sync", "notebooks_exec",
        "living_dossiers"
    } and all(c["returncode"] == 0 for c in e4_commands)
    ok = (
        n_archived > 200
        and len(e2_junk) == 0
        and len(e3_broken_links) == 0
        and len(e5_outside_ast) == 0
        and all_cmds_ok
        and e6_standalone.get("status") == "PASS"
    )
    return {
        "status": "PASS" if ok else "FAIL",
        "archived_files": n_archived,
        "e2_junk_artifacts": e2_junk,
        "e3_broken_or_escaped_links": e3_broken_links,
        "e5_ast_path_escapes": e5_outside_ast,
        "e4_e7_isolated_commands": e4_commands,
        "e6_standalone_per_file": e6_standalone,
        **elapsed(t0),
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    if not __debug__:
        raise SystemExit("Release verification requires assertions. Run without -O or PYTHONOPTIMIZE.")
    parser = argparse.ArgumentParser(description="Bidirectional sync & clean-room stranger-export verifier.")
    parser.add_argument("--sync-check", action="store_true", help="Run M6/M10 live-count & stale-claim check.")
    parser.add_argument("--standalone", action="store_true", help="Run E6 per-file standalone demonstrator gate.")
    parser.add_argument("--cleanroom", action="store_true", help="Run E1..E7 isolated tempdir stranger-export check.")
    parser.add_argument("--json", action="store_true", help="Print full JSON report.")
    parser.add_argument("--unit", action="store_true", help="Require the named unit evidence and run all discovered tests.")
    args = parser.parse_args(argv)

    if not args.sync_check and not args.cleanroom and not args.standalone and not args.unit:
        args.sync_check = True
        args.cleanroom = True

    out: Dict[str, object] = {}
    overall_ok = True
    if args.unit:
        overall_ok = verify_unit_evidence()
    if args.sync_check:
        sync_rep = run_bidirectional_sync_check(DOSSIERS_ROOT)
        out["bidirectional_sync"] = sync_rep
        overall_ok &= sync_rep["status"] == "PASS"
    if args.standalone and not args.cleanroom:
        st_rep = run_standalone_per_file_gate(DOSSIERS_ROOT / "demonstrators")
        out["standalone_per_file"] = st_rep
        overall_ok &= st_rep["status"] == "PASS"
    if args.cleanroom:
        cr_rep = run_cleanroom_stranger_export_gate(DOSSIERS_ROOT)
        out["cleanroom_export"] = cr_rep
        overall_ok &= cr_rep["status"] == "PASS"

    out["status"] = "PASS" if overall_ok else "FAIL"
    if args.json:
        print(json.dumps(out, indent=2))
    else:
        print(f"CLEAN-ROOM & BIDIRECTIONAL SYNC GATE ({sys.executable} {sys.version.split()[0]}): {out['status']}")
        if "bidirectional_sync" in out:
            bs = out["bidirectional_sync"]
            assert isinstance(bs, dict)
            print(f"  [M6/M10 Sync] status={bs['status']} live_counts={bs['live_counts']} stale_hits={len(bs['stale_count_or_state_hits'])}")  # type: ignore[arg-type]
            for h in bs["stale_count_or_state_hits"]:  # type: ignore[union-attr]
                print(f"    ! {h}")
        if "standalone_per_file" in out:
            st = out["standalone_per_file"]
            assert isinstance(st, dict)
            print(
                f"  [E6 Standalone] status={st['status']} "
                f"passed={st['passed_standalone_scripts']}/{st['total_standalone_scripts']} ({st['elapsed_ms']} ms)"
            )
            for fail_r in st["failures"]:  # type: ignore[union-attr]
                print(f"    ! {fail_r['script']}: rc={fail_r['returncode']} {fail_r['error_tail']}")
        if "cleanroom_export" in out:
            cr = out["cleanroom_export"]
            assert isinstance(cr, dict)
            e6 = cr["e6_standalone_per_file"]
            assert isinstance(e6, dict)
            print(
                f"  [E1..E7 Cleanroom] status={cr['status']} archived={cr['archived_files']} "
                f"broken_links={len(cr['e3_broken_or_escaped_links'])} ast_escapes={len(cr['e5_ast_path_escapes'])} "  # type: ignore[arg-type]
                f"e6_standalone={e6['passed_standalone_scripts']}/{e6['total_standalone_scripts']} "
                f"elapsed={cr['elapsed_ms']} ms"
            )
            for cmd_r in cr["e4_e7_isolated_commands"]:  # type: ignore[union-attr]
                print(f"    - {cmd_r['check']:<18}: rc={cmd_r['returncode']} ({cmd_r['elapsed_ms']} ms)")
                if cmd_r["returncode"] != 0:
                    print(f"      {cmd_r['error_tail']}")
            for fail_r in e6["failures"]:  # type: ignore[union-attr]
                print(f"    ! E6 {fail_r['script']}: rc={fail_r['returncode']} {fail_r['error_tail']}")
    return 0 if overall_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
