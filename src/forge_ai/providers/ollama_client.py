from typing import Any

import httpx

from forge_ai.core.config import Settings


class OllamaClient:
    """Small HTTP client for the local Ollama service."""

    def __init__(self, settings: Settings) -> None:
        self.base_url = settings.ollama_base_url.rstrip("/")
        self.chat_model = settings.ollama_chat_model
        self.embedding_model = settings.ollama_embedding_model
        self.timeout = settings.request_timeout_seconds

    def health_check(self) -> dict[str, Any]:
        """Return validated Ollama version information."""
        with httpx.Client(timeout=self.timeout) as client:
            response = client.get(f"{self.base_url}/api/version")
            response.raise_for_status()
            body: Any = response.json()

        if not isinstance(body, dict):
            raise RuntimeError(
                f"Ollama returned an invalid health-check response: {body!r}"
            )

        version = body.get("version")

        if not isinstance(version, str):
            raise RuntimeError(
                f"Ollama response does not contain a valid version: {body!r}"
            )

        return body

    def generate(self, prompt: str) -> str:
        """Generate one non-streaming response."""
        if not prompt.strip():
            raise ValueError("Prompt cannot be empty.")

        payload = {
            "model": self.chat_model,
            "prompt": prompt,
            "stream": False,
        }

        with httpx.Client(timeout=self.timeout) as client:
            response = client.post(
                f"{self.base_url}/api/generate",
                json=payload,
            )
            response.raise_for_status()
            body = response.json()

        generated_text = body.get("response")

        if not isinstance(generated_text, str):
            raise RuntimeError("Ollama returned an invalid response")

        return generated_text.strip()

    def embed(self, text: str) -> list[float]:
        """Create one embedding vector using Ollama."""
        if not text.strip():
            raise ValueError("Embedding input cannot be empty")

        payload = {
            "model": self.embedding_model,
            "input": text,
        }

        with httpx.Client(timeout=self.timeout) as client:
            response = client.post(
                f"{self.base_url}/api/embed",
                json=payload,
            )
            response.raise_for_status()
            body = response.json()

        # Current Ollama API format:
        # {"embeddings": [[0.1, 0.2, ...]]}
        embeddings = body.get("embeddings")

        if isinstance(embeddings, list) and embeddings:
            first_embedding = embeddings[0]

            if isinstance(first_embedding, list) and first_embedding:
                return [float(value) for value in first_embedding]

        # Compatibility with older Ollama response format:
        # {"embedding": [0.1, 0.2, ...]}
        legacy_embedding = body.get("embedding")

        if isinstance(legacy_embedding, list) and legacy_embedding:
            return [float(value) for value in legacy_embedding]

        raise RuntimeError(f"Ollama returned an unexpected embedding response: {body}")
