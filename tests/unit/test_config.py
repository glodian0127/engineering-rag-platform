from forge_ai.core.config import Settings


def test_default_settings_use_ollama() -> None:
    settings = Settings()

    assert settings.llm_provider == "ollama"
    assert settings.ollama_base_url == "http://localhost:11434"
    assert settings.ollama_chat_model
    assert settings.ollama_embedding_model
