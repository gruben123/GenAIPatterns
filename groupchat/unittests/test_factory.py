import unittest
from unittest.mock import patch

from src.llm.gemini_flash import GoogleLLM
from src.llm.factory import LLMFactory


class TestFactory(unittest.TestCase):
    def test_factory_creates_gemini_flash_llm(self):
        factory = LLMFactory()
        llm = factory.create_llm(
            provider_name="google", model_name="gemini-3.8-flash", temperature=0.5
        )

        self.assertEqual(llm.model_name, "gemini-3.8-flash")
        self.assertTrue(isinstance(llm, GoogleLLM))  # Check if it returns an object

    def test_factory_raises_value_error_for_unknown_provider(self):
        factory = LLMFactory()

        with self.assertRaises(ValueError) as context:
            factory.create_llm(
                provider_name="unknown", model_name="some-model", temperature=0.5
            )

        self.assertIn("Unknown LLM provider", str(context.exception))
