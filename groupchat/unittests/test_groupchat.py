import unittest
from unittest.mock import patch

from langgraph.graph import END
from langchain_core.messages import AIMessage, HumanMessage

from src.models.route import Route
from src.agents.groupchat import (
    manager,
    route_from_manager,
    make_participant,
    render_transcript,
)


class TestGroupChatManager(unittest.TestCase):
    def test_render_transcript_formats_messages(self):
        messages = [
            HumanMessage(content="Hi there"),
            AIMessage(content="Hello!", name="Alice"),
        ]

        result = render_transcript(messages)

        self.assertEqual("User: Hi there\n\nAlice: Hello!", result)

    def test_render_transcript_returns_assistant(self):
        messages = [
            AIMessage(content="Hello!"),
        ]

        result = render_transcript(messages)

        self.assertEqual("Assistant: Hello!", result)

    def test_manager_max_turns_finish(self):
        state = {"turns": 8, "messages": [], "next_speaker": ""}
        result = manager(state)

        self.assertEqual(result["next_speaker"], "FINISH")

    @patch("src.agents.groupchat.manager_llm")
    def test_manager_next_speaker_critic(self, mock_manager_llm):
        fake_route_response = Route(
            next="Critic", reason="The conversation needs a critical perspective."
        )

        # Set .invoke.return_value directly on mock_manager_llm
        mock_manager_llm.invoke.return_value = fake_route_response

        result = manager({"turns": 3, "messages": [], "next_speaker": ""})

        self.assertEqual(result["next_speaker"], "Critic")

    def test_route_from_manager_ends(self):
        result = route_from_manager({"next_speaker": "FINISH"})
        self.assertEqual(result, END)

    def test_route_from_manager_next_speaker(self):
        result = route_from_manager({"next_speaker": "Critic"})
        self.assertEqual(result, "Critic")

    def test_make_participant_returns_node(self):
        node = make_participant("Alice", "A friendly AI assistant.")
        self.assertTrue(callable(node))

    @patch("src.agents.groupchat.llm")
    def test_make_participant_node_behavior(self, mock_llm):
        node = make_participant("Alice", "A friendly AI assistant.")
        mock_llm.invoke.return_value = AIMessage(
            content="Hello, how can I assist you today?"
        )

        result = node({"messages": [], "turns": 0})

        self.assertEqual(
            "Hello, how can I assist you today?", result.get("messages")[0].content
        )

        self.assertEqual(1, result.get("turns"))
