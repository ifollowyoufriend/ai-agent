from time import perf_counter

DEFAULT_OLLAMA_HOST = "http://10.0.0.217:11434"
DEFAULT_MODEL = "qwen2.5-coder:7b"


def _get_client(host: str = DEFAULT_OLLAMA_HOST):
    """Create an Ollama client only when a model call is requested."""

    try:
        from ollama import Client
    except ModuleNotFoundError as exc:
        raise RuntimeError(
            "Ollama support is optional. Install it with "
            "`pip install -e .[llm]` and ensure an Ollama server is reachable "
            "before calling ask_model()."
        ) from exc

    return Client(host=host)


def ask_model(prompt: str, model: str = DEFAULT_MODEL) -> str:
    """Send a prompt to the local model."""

    print("Sending prompt to Qwen...")

    start = perf_counter()

    response = _get_client().chat(
        model=model,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    elapsed = perf_counter() - start

    print(f"Received response in {elapsed:.2f} seconds.")

    return response["message"]["content"]
