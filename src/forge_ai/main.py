from forge_ai.core.config import get_settings


def main() -> None:
    """Start the ForgeAI application."""
    settings = get_settings()

    print("ForgeAI Engineering Knowledge Platform")
    print(f"Environment: {settings.app_env}")
    print(f"LLM provider: {settings.llm_provider}")
    print(f"Chat model: {settings.ollama_chat_model}")


if __name__ == "__main__":
    main()
