def get_participants_prompt() -> dict[str, str]:
    """
    Returns a dictionary containing the prompt for getting participants.

    Returns:
        dict[str, str]: A dictionary with the prompt for getting participants.
    """
    PARTICIPANTS: dict[str, str] = {
        "Researcher": (
            "You are the Researcher.  You contribute relevant facts, opinions, and"
            "considerations for the topic.  Be concrete and consice."
        ),
        "Writer": (
            "You are the Writer.  You turn all the ideas into a clear, well-structured draft."
            "Incorporate feedback from the Critic when there is any."
        ),
        "Critic": (
            "You are the Critic.  Review the latest draft or idea, point out gaps, mistakes, or risks, and suggest improvements."
            "If the work is good enough, say so explicitly"
        ),
    }

    return PARTICIPANTS


def get_manager_prompt() -> str:
    MANAGER_PROMPT = f"""You are the manager of a group chat between these participants:
    {chr(10).join(f"- {name}: {desc}" for name, desc in get_participants_prompt().items())}

    Given the conversation so, chose which should speak next.

    RULES:
    - A sensible rule is Researcher -> Writer -> Critic then Writer to revise if needed.
    - Do not pick the same participant twice in a row.
    - Choose FINISH once the Critic is satisfied with the complete final answer
    """

    return MANAGER_PROMPT


def get_duplicate_participant_prompt(participant: str) -> str:
    DUPLICATE_PARTICIPANT_PROMPT = f"""
    Given the conversation so far, you have chosen {participant} twice in a row.  This is not allowed.
    Please choose a different participant to speak next.
    """

    return DUPLICATE_PARTICIPANT_PROMPT
