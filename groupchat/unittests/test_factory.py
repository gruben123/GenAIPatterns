import unittest
from unittest.mock import patch

from llm.gemini_flash import GoogleLLM
from src.llm.factory import LLMFactory


class TestFactory(unittest.TestCase):
    def test_factory_creates_gemini_flash_llm(self):
        factory = LLMFactory()
        llm = factory.create_llm(
            provider_name="google", model_name="gemini-3.8-flash", temperature=0.5
        )

        self.assertEqual(llm.model_name, "gemini-3.8-flash")
        self.assertTrue(isinstance(llm, GoogleLLM))  # Check if it returns an object
