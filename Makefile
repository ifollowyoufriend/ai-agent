.PHONY: install test compile check run

install:
	pip install -e ".[dev]"

test:
	pytest

compile:
	python -m compileall src

check: compile test

run:
	python -m agent.main --help