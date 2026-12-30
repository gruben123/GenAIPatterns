from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel

from src.llm.llm_provider import LLMProvider


class GoogleLLM(LLMProvider):
    def __init__(self, model_name: str, temperature: float = 0.5):
        self.model_name = model_name
        self.temperature = temperature

    @classmethod
    def with_structured_output[T](
        cls, model_name: str, temperature: float, output_model: T
    ):
        return cls.with_structured_output(output_model)

    def generate_LLM(self, output_model):
        return ChatGoogleGenerativeAI(
            model=self.model_name, temperature=self.temperature
        )
