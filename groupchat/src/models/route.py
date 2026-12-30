from typing import Literal
from pydantic import BaseModel, Field


class Route(BaseModel):
    next: Literal["Researcher", "Writer", "Critic", "Manager", "FINISH"] = Field(
        description="The next participant to speak, or FINISH if the conversation is complete."
    )
    reason: str = Field(description="One short sentence explaining the choice.")
