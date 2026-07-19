"""
Entry point for the Knowledge Service.
"""

from utils.ollama_client import OllamaClient


def main() -> None:
    """Run a simple prompt against Ollama."""

    client = OllamaClient()

    prompt = (
        "You are a helpful AI assistant. "
        "Introduce yourself in two short sentences."
    )

    response = client.generate(prompt)

    print("\n===== RESPONSE =====\n")
    print(response)


if __name__ == "__main__":
    main()
