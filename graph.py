from langgraph.graph import StateGraph, MessagesState, START, END
from langgraph.graph.message import add_messages
from typing import TypedDict, Annotated
from modules.action import ask_agent

class AgentState(TypedDict):
    messages: Annotated[list, add_messages]
    user_id: str


def watch_dog_node(state: AgentState, agent):

    return
