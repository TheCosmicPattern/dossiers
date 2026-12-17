#!/usr/bin/env python3
"""Unified Test & Benchmark Runner for Standalone Mathematical Demonstrators.

Discovers and executes all standalone `*.py` demonstrators in this directory
(excluding `run_all.py` and `__init__.py`) using the active Python interpreter,
forwarding any active `-W` warning filters, verifying exit code 0, and printing
an aligned execution summary table.

License: Apache-2.0 (pure Python 3.9+ standard library, zero external dependencies).

Evaluation Order (Subprocess Isolation & Flag Forwarding Precedence):
  - `discover_demonstrators()` enumerates and lexicographically orders all standalone `*.py`
    modules FIRST, then spawns each script in an isolated child process inheriting `-B` (zero
    `.pyc` write pollution) and every active `-W` warning filter (`sys.warnoptions`) BEFORE
    collecting exit codes and stdout line counts. Importing all 19 scripts in a single shared
    interpreter process would share module state and mask `-W error` compile-time escape warnings.

Minimal Interface (Zero Intra-Repo Coupling):
  - Each demonstrator communicates with `run_all.py` solely through `(returncode, stdout, stderr)`
    and runs with `cwd=DEMONSTRATORS_DIR`. Success here does not establish portability.
    An independent run outside this tree must also exclude sibling files.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys
import time
from typing import List, Optional, Sequence, Tuple

sys.dont_write_bytecode = True

if not __debug__:
    raise SystemExit("The suite requires assertions. Run without -O or PYTHONOPTIMIZE.")

DEMONSTRATORS_DIR = Path(__file__).resolve().parent
EXCLUDED_NAMES = {"run_all.py", "__init__.py"}


def discover_demonstrators(directory: Path = DEMONSTRATORS_DIR) -> List[Path]:
    """Return sorted list of demonstrator scripts in `directory`."""
    return sorted(
        p for p in directory.glob("*.py") if p.is_file() and p.name not in EXCLUDED_NAMES
    )


def run_single_demonstrator(script_path: Path) -> Tuple[str, int, float, int, str]:
    """Execute one demonstrator subprocess and return (name, returncode, ms, out_lines, stderr)."""
    cmd = [sys.executable, "-B", *[f"-W{w}" for w in sys.warnoptions], str(script_path)]
    t0 = time.perf_counter()
    proc = subprocess.run(
        cmd,
        cwd=str(script_path.parent),
        capture_output=True,
        text=True,
        check=False,
    )
    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    out_lines = len([ln for ln in proc.stdout.splitlines() if ln.strip()])
    err_msg = (proc.stderr or proc.stdout).strip()
    return script_path.name, proc.returncode, elapsed_ms, out_lines, err_msg


def required_demonstrators() -> List[str]:
    """Names required both in this tree and in the isolated export."""
    return [
        "boson_fermion_stabilizer_and_symplectic_pauli.py",
        "coalescing_nodes_divided_differences.py",
        "collatz_seam_carry_and_horizon_bit.py",
        "dirichlet_greens_carry_and_schur_memory.py",
        "integer_lattice_torsion_solver.py",
        "lossless_bf16_weight_compression.py",
        "multiply_free_quantized_matmul.py",
        "non_von_neumann_epoch_and_untime_control.py",
        "nonabelian_gauge_holonomy_and_cographic_faults.py",
        "presentation_deck_hamming_instrument.py",
        "prime_constants_lenses_and_ideal_splitting.py",
        "projective_mobius_tropical_and_cyclic_fixpoint.py",
        "relational_schema_repair_and_polarized_horn.py",
        "relativistic_ephemeris_and_lensing_tomography.py",
        "rope_way_extrapolation_and_barycentric_kv.py",
        "sensor_calibration_permutation_tomography.py",
        "spectral_deconvolution_and_secded_stream.py",
        "spiked_casorati_svd_and_fd_epoch_sieve.py",
        "unicode_math_homograph_sanitizer.py",
    ]
def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Run all standalone demonstrators.")
    parser.add_argument(
        "--sequential",
        action="store_true",
        help="Execute demonstrators sequentially instead of concurrently.",
    )
    args = parser.parse_args(argv)
    expected_names = required_demonstrators()
    scripts = discover_demonstrators()
    found_names = [s.name for s in scripts]
    if found_names != expected_names:
        raise SystemExit(f"Expected exactly these 19 demonstrators {expected_names}, found {found_names}")

    suite_t0 = time.perf_counter()
    if args.sequential:
        results = [run_single_demonstrator(s) for s in scripts]
    else:
        with ThreadPoolExecutor(max_workers=min(8, len(scripts))) as pool:
            results = list(pool.map(run_single_demonstrator, scripts))
    suite_ms = (time.perf_counter() - suite_t0) * 1000.0

    print(f"DEMONSTRATOR SUITE EXECUTION SUMMARY ({sys.executable} {sys.version.split()[0]})")
    print("-" * 88)
    print(f"{'#':>2} | {'Demonstrator Script':<48} | {'Status':<6} | {'Time (ms)':>10} | {'Out Lines':>9}")
    print("-" * 88)
    failures: List[Tuple[str, int, str]] = []
    for idx, (name, rc, ms, n_lines, err_msg) in enumerate(results, start=1):
        if rc == 0 and not n_lines:
            rc, err_msg = 1, "No demonstration output"
        status = "PASS" if rc == 0 else f"FAIL({rc})"
        print(f"{idx:>2} | {name:<48} | {status:<6} | {ms:>10.1f} | {n_lines:>9}")
        if rc != 0:
            failures.append((name, rc, err_msg))
    print("-" * 88)
    print(
        f"Passed {len(results) - len(failures)}/{len(results)} demonstrators "
        f"(wall-clock {suite_ms:.1f} ms)."
    )

    if failures:
        for name, rc, err_msg in failures:
            print(f"\n[FAILURE] {name} exited with code {rc}:\n{err_msg}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
