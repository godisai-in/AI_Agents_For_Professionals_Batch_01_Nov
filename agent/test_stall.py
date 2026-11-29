"""Offline checks for the shared model setup. No request is sent to Groq."""
import os
import unittest

from langchain_groq import ChatGroq

os.environ.setdefault("GROQ_API_KEY", "test-key-not-real")

import stall  # noqa: E402  (the key must exist before the model is created)


class ModelTest(unittest.TestCase):
    def test_chat_model_comes_from_groq(self):
        self.assertIsInstance(stall.model, ChatGroq)
        self.assertEqual(stall.model.model_name, "openai/gpt-oss-20b")


if __name__ == "__main__":
    unittest.main()
