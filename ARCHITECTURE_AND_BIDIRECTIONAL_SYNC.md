# Deterministic Build Graph & Clean-Room Verification Protocol

<!-- COSMIC-NAV-TOP -->
> **[Overview](README.md)** · **[Demonstrators](demonstrators/README.md)** · **[Master Index](ALPHABET_DOSSIER_INDEX.md)** · **[Bit-by-Bit Guide](BIT_BY_BIT_GUIDE.md)** · **[Methods](METHODS.md)**
<!-- COSMIC-NAV-TOP -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/bidirectional_architecture.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/bidirectional_architecture_light.svg">
  <img alt="Deterministic Build Graph and Clean-Room Verification Gate" src="assets/bidirectional_architecture_light.svg" width="100%">
</picture>

This document specifies the deterministic dependency graph connecting the Python verification engines, JSON certificates, standalone dossiers, SVG figures, notebooks, benchmarks, and clean-room export checks inside [`TheCosmicPattern/dossiers`](https://github.com/TheCosmicPattern/dossiers).

---

## 1. Four-Layer Build & Verification Graph

| Layer | Source Modules | Generated Outputs | Consistency Checks |
| :--- | :--- | :--- | :--- |
| **A. Mathematical & Specification Engines** | [`demonstrators/*.py`](demonstrators/README.md) (`19` modules), [`general_mathematics_continuum.py`](methodologies/general_mathematics_continuum.py) (`12` pillars), [`implicative_math_engine.py`](methodologies/implicative_math_engine.py) (`139` roles), [`functionality_fields_topos_data.py`](methodologies/functionality_fields_topos_data.py) (`8` fields), [`ten_level_and_construct_data.py`](methodologies/ten_level_and_construct_data.py), [`operator_and_scene_data.py`](methodologies/operator_and_scene_data.py) | Deterministic JSON certificates (`IMPLICATIVE_DOSSIER_ATLAS.json`, `GENERAL_CONTINUATION_CERTIFICATE.json`, `IMPLICATION_4096_AND_COMPLETION_CERTIFICATE.json`) and `165` standalone `.md` dossiers | [`word_implication_scene_immune.py`](methodologies/word_implication_scene_immune.py) cross-checks every generated role dossier's witness counts (`U`, `E`, `\|N(R)\|`, `\|H(Omega)\|`) against `IMPLICATIVE_DOSSIER_ATLAS.json` |
| **B. Visual, Notebook & Benchmark Surfaces** | [`methodologies/generate_visual_assets.py`](methodologies/generate_visual_assets.py), [`methodologies/generate_notebooks.py`](methodologies/generate_notebooks.py), [`benchmarks/run_benchmarks.py`](benchmarks/run_benchmarks.py), [`methodologies/explore.py`](methodologies/explore.py), [`tests/test_suite.py`](tests/test_suite.py), [`pyproject.toml`](pyproject.toml) | [`assets/*.svg`](assets/README.md), [`notebooks/*.ipynb`](notebooks/README.md), benchmark tables ([`benchmarks/README.md`](benchmarks/README.md)), and `pip install .` / `unittest` entry points | `--check` flags recompute SVG bytes and re-execute every notebook code cell from scratch, failing immediately on any drift from Layer A |
| **C. Clean-Room & Sync Gates** | [`methodologies/cleanroom_and_sync_gate.py`](methodologies/cleanroom_and_sync_gate.py), [`methodologies/completion_of_understanding.py`](methodologies/completion_of_understanding.py), [`methodologies/word_implication_scene_immune.py`](methodologies/word_implication_scene_immune.py) | Verification report across Python `3.9` through `3.15+` (`-B -W error`) and GitHub Actions (`.github/workflows/verify.yml`) | Exports the repository via `tar` into an isolated `tempfile.TemporaryDirectory()` with ambient environment variables stripped, verifying `E1–E7` and live count parity `M6/M10` |
| **D. Staged Repositories & Proofs** | [`org_constellation/`](org_constellation/README.md) (`.github`, `the-cosmic-pattern`, `dossiers`, `complement-and-carry`, `ascii-hamming-silicon`), [`CITATION.cff`](CITATION.cff), [`ECOSYSTEM_OUTREACH_AND_PR_PLAYBOOK.md`](ECOSYSTEM_OUTREACH_AND_PR_PLAYBOOK.md) | 5 `Apache-2.0` staged repositories + self-contained exact-arithmetic proof snippets | Every staged script and proof snippet runs in pure Python `3.9+` with zero external dependencies |

---

## 2. Deterministic Rebuild Workflows

### Updating a Standalone Demonstrator (`demonstrators/*.py`)
1. Edit or add the zero-import script in `demonstrators/` and register its filename in `expected_names` inside [`demonstrators/run_all.py`](demonstrators/run_all.py).
2. Add corresponding benchmark or unit-test coverage in [`benchmarks/run_benchmarks.py`](benchmarks/run_benchmarks.py) and [`tests/test_suite.py`](tests/test_suite.py).
3. Update summary tables in [`README.md`](README.md), [`demonstrators/README.md`](demonstrators/README.md), [`CITATION.cff`](CITATION.cff), and [`org_constellation/`](org_constellation/README.md).
4. Run the sync and clean-room verifier:
   ```bash
   python3 -B -W error methodologies/cleanroom_and_sync_gate.py --sync-check --cleanroom
   ```

### Updating a Specification Module or Continuum Pillar (`methodologies/*.py`)
1. Edit the source definition in `general_mathematics_continuum.py`, `ten_level_and_construct_data.py`, `operator_and_scene_data.py`, `functionality_fields_topos_data.py`, or `role_breakthroughs_2026.py`.
2. In an isolated working copy, regenerate the certificates, pages, diagrams and notebooks. Compare every changed passage with the authored text before importing a change. Preserve worked examples, hypotheses and exceptions in the generator inputs. A successful export compares the outgoing files and does not establish that a rebuild preserves the source.
   ```bash
   python3 -B methodologies/general_mathematics_continuum.py --self-test --export-json
   python3 -B methodologies/implicative_math_engine.py --self-test --export-atlas
   python3 -B methodologies/verify_and_build_dossiers.py
   python3 -B methodologies/generate_visual_assets.py
   python3 -B methodologies/generate_notebooks.py
   python3 -B methodologies/completion_of_understanding.py --self-test --export-json --audit-all
   ```
3. Run the isolated clean-room gate:
   ```bash
   python3 -B -W error methodologies/cleanroom_and_sync_gate.py --sync-check --cleanroom
   ```

---

## 3. Clean-Room Export Gate (`E1` .. `E7` + `M6 / M10`)

[`methodologies/cleanroom_and_sync_gate.py`](methodologies/cleanroom_and_sync_gate.py) tests a clean release tarball inside a fresh temporary directory:

| Gate | What It Verifies Inside a Fresh `TemporaryDirectory` |
| :--- | :--- |
| `E1` (Tarball Export) | Packs tracked repository files (excluding `.git`, `__pycache__`, `.DS_Store`, and local ignored directories) and extracts into an isolated temp directory with ambient `RX_*` and `PYTHONPATH` variables removed. |
| `E2` (Zero Bytecode / OS Artifacts) | Confirms zero `.pyc`, `__pycache__`, or `.DS_Store` entries exist in the exported tree. |
| `E3` (Contained Relative Links & Visuals) | Resolves every relative Markdown link and embedded image target inside the temp directory, confirming `0` broken targets and `0` `..` escapes outside the repository root. |
| `E4` (Isolated Test & Benchmark Execution) | Runs `python3 -m unittest discover -s tests`, `demonstrators/run_all.py`, `generate_visual_assets.py --check`, and `generate_notebooks.py --check` inside the temp directory. |
| `E5` (Zero External Path Escapes) | Parses the Python AST of every exported `.py` file to verify no string literal contains local home-directory prefixes and no static `open()`/`Path()` escapes above the repository root. |
| `E6` (Per-File Standalone Execution, `19/19`) | Copies every demonstrator `.py` script individually into its own completely empty temporary directory (zero sibling files, stripped env) and executes `python3 -B -W error <script>.py`. |
| `M6` (Exposition Hygiene) | Checks active Markdown files for leftover chronology/session narration. |
| `M10` (Live-Count & Version Parity) | Cross-checks live counts (`19` demonstrators, `12` continuum pillars, `139` roles, `8` Functionality Fields, `33` scenes) and `pyproject.toml` version parity across `README.md`, `CITATION.cff`, `SECURITY.md`, `.github/workflows/verify.yml`, `demonstrators/README.md`, `benchmarks/README.md`, and `org_constellation/`. |

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: **[Overview](README.md)** · **[Demonstrators](demonstrators/README.md)** · **[Master Index](ALPHABET_DOSSIER_INDEX.md)** · **[Bit-by-Bit Guide](BIT_BY_BIT_GUIDE.md)** · **[Continuum Pillars](CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md)**
<!-- COSMIC-NAV-BOTTOM -->
