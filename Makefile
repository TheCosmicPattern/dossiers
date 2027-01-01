PYTHON ?= python3
PYFLAGS := -B -W error

.PHONY: help test installed bench demonstrators standalone continuum audit cleanroom assets notebooks verify

help:
	@echo "Targets for the-cosmic-pattern (pure Python 3.9+ stdlib):"
	@echo "  make test          Run doctests, required unit tests and deliberate failure controls"
	@echo "  make installed     Test the installed library against this checkout after pip install ."
	@echo "  make demonstrators Run all 21 standalone problem demonstrators"
	@echo "  make standalone    Run each of the 21 demonstrators alone in an empty temp dir (E6)"
	@echo "  make bench         Run the 10-domain head-to-head benchmark suite"
	@echo "  make continuum     Verify all 12 parameter-free continuum pillars"
	@echo "  make assets        Regenerate light & dark SVG phase portraits"
	@echo "  make notebooks     Regenerate and execute zero-setup Jupyter notebooks"
	@echo "  make audit         Run immune, link, GFM, and sync hygiene checks"
	@echo "  make cleanroom     Run isolated clean-room tar export & E6 standalone verification"
	@echo "  make verify        Run the local checks including isolated export verification"

test:
	$(PYTHON) $(PYFLAGS) demonstrators/boson_fermion_stabilizer_and_symplectic_pauli.py --check-steane-table shipping_pack/E2_Bose_Fermi_QEC_Letter.tex
	$(PYTHON) $(PYFLAGS) -m doctest cosmic_pattern/__init__.py
	$(PYTHON) $(PYFLAGS) methodologies/cleanroom_and_sync_gate.py --unit

installed:
	$(PYTHON) -I $(PYFLAGS) tests/test_public_api_and_packaging.py --installed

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
	@report=$$(mktemp) || exit 1; trap 'rm -f "$$report"' EXIT; \
	failed=0; \
	for check in word_implication_scene_immune completion_of_understanding; do \
		if $(PYTHON) $(PYFLAGS) methodologies/$$check.py --self-test --audit-all > "$$report" && test -s "$$report"; then \
			echo "PASS $$check"; \
		else \
			echo "FAIL $$check"; cat "$$report"; failed=1; \
		fi; \
	done; exit $$failed
	$(PYTHON) $(PYFLAGS) methodologies/cleanroom_and_sync_gate.py --sync-check

cleanroom:
	$(PYTHON) $(PYFLAGS) methodologies/cleanroom_and_sync_gate.py --sync-check --cleanroom

verify: test demonstrators bench continuum audit cleanroom
