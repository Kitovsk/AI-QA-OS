"""
Client for communicating with a local Ollama server.
"""

from __future__ import annotations

import os
from pathlib import Path

import requests
from dotenv import load_dotenv

# Загружаем .env из корня проекта
PROJECT_ROOT = Path(__file__).resolve().parents[4]
load_dotenv(PROJECT_ROOT / ".env")

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.1:8b")


class OllamaClient:
    """Simple client for Ollama API."""

    def __init__(self) -> None:
        self.url = f"{OLLAMA_HOST}/api/generate"

    def generate(self, prompt: str) -> str:
        """Send prompt to Ollama and return generated text."""

        response = requests.post(
            self.url,
            json={
                "model": OLLAMA_MODEL,
                "prompt": prompt,
                "stream": False,
            },
            timeout=120,
        )

        response.raise_for_status()

        return response.json()["response"]
