# Contributing to Dossiers

[Find open work](https://github.com/users/TheCosmicPattern/projects/2/views/2) · [Report a discrepancy](https://github.com/TheCosmicPattern/dossiers/issues/new) · [Check a revision](https://github.com/TheCosmicPattern/dossiers/actions/workflows/verify.yml)

An example is enough to start. In the issue chooser, use **Mathematical question or proposal** for a proof step you cannot follow, a benchmark comparison or an integration. Use **Bug or Counterexample Report** when a stated result disagrees with a calculation or run. For a fix, link the issue in your pull request and include a case that would fail without the change.

## Changing a generated argument

Find the heading in [the generators](methodologies/). Numeral proofs live in `numeral_and_duel3_data.py`, presentation proofs in `presentation_and_tenet_data.py` and operator proofs in `operator_and_scene_data.py` or `ten_level_and_construct_data.py`. Rebuild in a disposable copy and compare each affected page with the published text. Preserve any independent edits. Include the source and reviewed pages together.

Run `python3 -B methodologies/verify_and_build_dossiers.py --check-inventory`. If links changed, use `--refresh-inventory`, inspect the diff and check again. Run `make verify`. The inventory checks links. The clean-room check withholds selected pages and requires their exact reconstruction. [See a case where these checks diverged](https://github.com/TheCosmicPattern/dossiers/issues/3).

## Design Requirements

1. **Zero External Runtime Dependencies**:
   - All modules in `cosmic_pattern/`, `demonstrators/`, `benchmarks/`, and `methodologies/` run on standard-library CPython `3.9` through `3.15+` (`fractions`, `math`, `itertools`, `struct`, `zlib`, `ast`, `unicodedata`, `typing`).
   - Do not add `numpy`, `scipy`, `torch`, or third-party runtime imports to core scripts; keep external library comparisons in isolated optional benchmark scripts or external pull requests.
2. **Exact Reference Arithmetic**:
   - Every floating-point or bit-packed fast path is paired with an exact `int` or `fractions.Fraction` reference test inside `main()` and `tests/`.
   - Separate identities proved at finite scale from open asymptotic questions using explicit scope guards.
3. **Standalone Sufficiency**:
   - Each module in `demonstrators/` runs standalone (`python3 demonstrators/<module>.py`) with zero intra-repository imports so researchers can copy a single file directly into an external project under `Apache-2.0`.
   - Public library re-exports live in [`cosmic_pattern/__init__.py`](cosmic_pattern/__init__.py).

## Local Development & Verification

Clone the repository and run the verification suite with bytecode generation disabled (`-B`) and warnings treated as errors (`-W error`):

```bash
# Install. There are no third-party RUNTIME dependencies; the BUILD needs
# setuptools >= 61 for PEP 621 metadata, which pip fetches into an isolated
# build environment. Do not pass --no-build-isolation: it forces the venv's
# bundled setuptools, and a version below 61 ignores the whole [project]
# table and installs nothing while reporting success.
python3 -m pip install .

# For development, an editable install additionally needs pip >= 21.3 (PEP 660):
# python3 -m pip install -e .

# Run unit tests and API doctests:
make test

# Run all 19 standalone demonstrators (plus E6 per-file isolation) and 10 reference benchmarks:
make demonstrators
make standalone
make bench

# Run visual, notebook, vocabulary-hygiene, and clean-room export checks:
make audit
make cleanroom
```

## Adding or Updating a Demonstrator

1. Place the standalone module in `demonstrators/<domain_topic>.py` with typed public functions, inline `evaluation order` stage-order notes, `minimal interface` interface notes, and a deterministic `main()` test runner returning `0`.
2. Re-export general-purpose library functions in [`cosmic_pattern/__init__.py`](cosmic_pattern/__init__.py) with a runnable `doctest` example.
3. Add unit tests in `tests/` and, where applicable, a quantitative comparison against standard baselines in [`benchmarks/run_benchmarks.py`](benchmarks/run_benchmarks.py).
4. Run `make cleanroom` before opening a pull request to verify zero broken links, zero count drift, and isolated clean-room execution.

## Licensing

By submitting a contribution, you agree that your contribution is licensed under the **[Apache License, Version 2.0](LICENSE)** (including its explicit Section 3 patent grant).
