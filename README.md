# Homelab AI Agent

Personal AI automation agent for homelab management.

## Developer setup

This project uses a `src/` layout and is configured so pytest can discover tests and import the local package without manually setting `PYTHONPATH`.

From a fresh clone, install the development dependencies with:

```bash
python -m pip install -e ".[dev]"
```

Codex environments can run the same setup automatically with:

```bash
./.codex/setup.sh
```

## Validation

Run the standard checks with:

```bash
python -m compileall src
pytest
make check
```

`make check` runs compilation and the pytest suite.

## Optional runtime dependencies

The LLM tool integrates with Ollama, but Ollama is optional for development and is not required merely to import `agent.tools.llm` or run the default test suite. To call `ask_model()` against an Ollama server, install the optional extra and make sure the configured Ollama host is reachable:

```bash
python -m pip install -e ".[llm]"
```

The default model configuration expects an Ollama-compatible server and the `qwen2.5-coder:7b` model. Tests mock the Ollama client instead of requiring a live server.
