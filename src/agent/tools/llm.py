from time import perf_counter

try:
    from ollama import Client
except ModuleNotFoundError:  # pragma: no cover - exercised only without optional dep
    Client = None


class MissingOllamaClient:
    """Raises a helpful error when the Ollama package is unavailable."""

    def chat(self, *args, **kwargs):
        raise ModuleNotFoundError(
            "Install the 'ollama' package to use the LLM client."
        )


client = (
    Client(host="http://10.0.0.217:11434")
    if Client is not None
    else MissingOllamaClient()
)


def ask_model(prompt: str) -> str:
    """Send a prompt to the local model."""

    print("Sending prompt to Qwen...")

    start = perf_counter()

    response = client.chat(
        model="qwen2.5-coder:7b",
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