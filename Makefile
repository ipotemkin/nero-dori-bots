PYTHON ?= python3
VENV ?= .venv
VENV_PYTHON := $(VENV)/bin/python

.PHONY: venv install refresh doctor clean-wheelhouse clean-venv reinstall \
	run neo dori

run:
	$(VENV_PYTHON) -m bots $(ARGS)

neo:
	$(VENV_PYTHON) -m bots -b nero

dori:
	$(VENV_PYTHON) -m bots -b dori

venv:
	$(PYTHON) -m venv $(VENV)

install:
	pipi

offline-install:
	$(VENV)/bin/python -m pip install --no-index \
		--find-links $$HOME/.local/pip/wheelhouse \
		-r requirements.txt

upgrade-pip:
	./$(VENV)/bin/python -m pip install --upgrade pip --timeout 60

refresh:
	pipi-refresh

doctor:
	pipi-doctor

clean-wheelhouse:
	pipi-clean

clean-venv:
	rm -rf $(VENV)

reinstall: clean-venv venv install
