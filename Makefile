PYTHON ?= python3
PYFLAGS := -B -W error

.PHONY: help test bench demonstrators standalone continuum audit cleanroom assets notebooks verify

help:
	@echo "Targets for the-cosmic-pattern (pure Python 3.9+ stdlib):"
	@echo "  make test          Run unit tests and cosmic_pattern API doctests"
	@echo "  make demonstrators Run all 19 standalone problem demonstrators"
	@echo "  make standalone    Run each of the 19 demonstrators alone in an empty temp dir (E6)"
	@echo "  make bench         Run the 10-domain head-to-head benchmark suite"
	@echo "  make continuum     Verify all 12 parameter-free continuum pillars"
	@echo "  make assets        Regenerate light & dark SVG phase portraits"
	@echo "  make notebooks     Regenerate and execute zero-setup Jupyter notebooks"
	@echo "  make audit         Run immune, link, GFM, and sync hygiene checks"
	@echo "  make cleanroom     Run isolated clean-room tar export & E6 standalone verification"
	@echo "  make verify        Run the full CI verification pipeline"

test:
	$(PYTHON) $(PYFLAGS) -m doctest cosmic_pattern/__init__.py
	$(PYTHON) $(PYFLAGS) -m unittest discover -s tests -v

demonstrators:
	$(PYTHON) $(PYFLAGS) demonstrators/run_all.py

standalone:
	$(PYTHON) $(PYFLAGS) methodologies/cleanroom_and_sync_gate.py --standalone

bench:
	$(PYTHON) $(PYFLAGS) benchmarks/run_benchmarks.py

continuum:
	$(PYTHON) $(PYFLAGS) methodologies/general_mathematics_continuum.py --self-test

assets:
	$(PYTHON) $(PYFLAGS) methodologies/generate_visual_assets.py

notebooks:
	$(PYTHON) $(PYFLAGS) methodologies/generate_notebooks.py

audit:
	$(PYTHON) $(PYFLAGS) methodologies/generate_visual_assets.py --check
	$(PYTHON) $(PYFLAGS) methodologies/generate_notebooks.py --check
	$(PYTHON) $(PYFLAGS) methodologies/word_implication_scene_immune.py --self-test --audit-all > /dev/null
	$(PYTHON) $(PYFLAGS) methodologies/completion_of_understanding.py --self-test --audit-all > /dev/null
	$(PYTHON) $(PYFLAGS) methodologies/cleanroom_and_sync_gate.py --sync-check

cleanroom:
	$(PYTHON) $(PYFLAGS) methodologies/cleanroom_and_sync_gate.py --sync-check --cleanroom

verify: test demonstrators bench continuum audit
