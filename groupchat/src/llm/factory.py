from src.llm.gemini_flash import GoogleLLM
from src.llm.llm_provider import LLMProvider


class LLMFactory:
    _registry: dict[str, type[LLMProvider]] = {
        "google": GoogleLLM,
    }

    @classmethod
    def create_llm(cls, provider_name: str, **kwargs) -> LLMProvider:
        provider_class = cls._registry.get(provider_name)
        if not provider_class:
            raise ValueError(f"Unknown LLM provider: {provider_name}")

        return provider_class(**kwargs)
