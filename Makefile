.PHONY: install test compile check run

install:
	pip install -e ".[dev]"

test:
	PYTHONPATH=src pytest tests

compile:
	python -m compileall src

check: compile test

run:
	PYTHONPATH=src python -m agent.main --help