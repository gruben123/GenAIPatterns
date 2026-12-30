import sys

from langchain_core.messages import HumanMessage, AIMessage, BaseMessage, SystemMessage
from langgraph.graph import START, END, StateGraph

from dotenv import load_dotenv
from src.helpers.create_graph_image import render, render_text
from src.llm.factory import LLMFactory as factory
from src.prompt import (
    get_participants_prompt,
    get_manager_prompt,
    get_duplicate_participant_prompt,
)
from src.state.group_chat_state import GroupChatState
from src.models.route import Route

load_dotenv()

MODEL_NAME = "gemini-3.8-flash"
MAX_TURNS = 8

# llm2 = GoogleLLM(model_name=MODEL_NAME, temperature=0.5)
llm = factory.create_llm(
    provider_name="google", model_name=MODEL_NAME, temperature=0.5
).generate_LLM(Route)
# llm = ChatGoogleGenerativeAI(model=MODEL_NAME, temperature=0.5)


def render_transcript(messages: list[BaseMessage]) -> str:
    lines = []

    for m in messages:
        speaker = getattr(m, "name", None) or (
            "User" if isinstance(m, HumanMessage) else "Assistant"
        )
        lines.append(f"{speaker}: {m.content}")

    return "\n\n".join(lines)


manager_llm = llm.with_structured_output(Route)


def manager(state: GroupChatState) -> dict:
    turns = state.get("turns", 0)

    # safety check so we can avoid infinite loops
    if turns >= MAX_TURNS:
        return {"next_speaker": "FINISH"}

    system_prompt = (
        f"{get_duplicate_participant_prompt(state['next_speaker']) if state.get('twice_invoked_in_a_row', False) else ''}"
        + get_manager_prompt()
    )

    decision: Route = manager_llm.invoke(
        [
            SystemMessage(content=system_prompt),
            HumanMessage(
                content=f"Conversation so far:\n{render_transcript(state['messages'])}"
            ),
        ]
    )

    if check_same_participant_called_twice_in_row(state, decision.next):
        return {"next_speaker": "manager", "twice_invoked_in_a_row": True}

    print(f"\n[manager] -> {decision.next} ({decision.reason})")

    return {"next_speaker": decision.next}


def check_same_participant_called_twice_in_row(
    state: GroupChatState, next_participant_name: str
) -> bool:
    """
    Check if the participant just finished the action and not to call it twice in a row.
    """

    if state["next_speaker"] == next_participant_name:
        return True

    return False


def route_from_manager(state: GroupChatState) -> str:
    return END if state["next_speaker"] == "FINISH" else state["next_speaker"]


def make_participant(name: str, persona: str):
    def node(state: GroupChatState) -> dict:
        prompt = [
            SystemMessage(
                content=(
                    f"{persona}\n\nYou are in a group chat.  Reply only as {name}, "
                    "in at most 150 words.  Do not prefix your reply with your name."
                )
            ),
            HumanMessage(
                content=f"Conversation so far: \n\n{render_transcript(state['messages'])}"
            ),
        ]

        reply = llm.invoke(prompt)
        print(f"\n[{name}]\n{reply.content}")

        return {
            "messages": [AIMessage(content=reply.content, name=name)],
            "turns": state.get("turns", 0) + 1,
        }

    return node


def build_graph():
    graph = StateGraph(GroupChatState)

    graph.add_node("manager", manager)

    for name, persona in get_participants_prompt().items():
        graph.add_node(name, make_participant(name, persona))

    graph.add_edge(START, "manager")

    # manger -> chosen participant or END
    graph.add_conditional_edges(
        "manager",
        route_from_manager,
        {
            **{name: name for name in get_participants_prompt()},
            "manager": "manager",
            END: END,
        },  # this will give {'Researcher':'Researcher', 'Writer':'Writer', 'Critic':'Critic', END:END} -> this third param maps from router_for_manager
    )

    # every participant reports back to manager
    for (
        name
    ) in (
        get_participants_prompt()
    ):  # loops over the keys only and not (key,value) pairs
        graph.add_edge(name, "manager")

    return graph.compile()


# =====entry point======
if __name__ == "__main__":
    topic = (
        " ".join(sys.argv[1:])
        or "Plan a 3-day trip to Matehuala, MX on a modest budget."
    )

    app = build_graph()
    render(app)  # render the graph as a PNG image
    render_text(app)  # render the graph as text
    final_state = app.invoke(  # invoke returns the final state dictionary
        {"messages": [HumanMessage(content=topic)], "next_speaker": "", "turns": 0},
        config={
            "recursion_limit": 50
        },  # recursion_limit is a safety rail to only allow 50 nodes transitions
    )

    print("\n" + "=" * 70)
    print("FINAL TRANSCRIPT")
    print("=" * 70)

    print(render_transcript(final_state["messages"]))
