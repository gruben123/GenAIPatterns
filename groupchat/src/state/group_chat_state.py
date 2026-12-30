from typing import Annotated, TypedDict
from langgraph.graph import add_messages
from langchain_core.messages import BaseMessage


class GroupChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
    next_speaker: str
    turns: int
    twice_invoked_in_a_row: bool
