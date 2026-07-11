from time import perf_counter

from ollama import Client

client = Client(host="http://10.0.0.217:11434")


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