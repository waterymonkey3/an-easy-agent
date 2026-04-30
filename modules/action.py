from langchain_core.messages import HumanMessage
from modules.agent import create_watch_dog
import os





def invoke_agent(agent, question: str) -> str:
    response = agent.invoke({"messages": [HumanMessage(content=question)]})
    return response

def ask_agent(agent, question: str) -> str:
    response = invoke_agent(agent, question)
    return response['messages'][-1].content

def talk_to_agent(agent):
    q = input()
    response = invoke_agent(agent, q)
    return response['messages'][-1].content


def watch_dog(question: str) -> str:
    dog = create_watch_dog()
    response = ask_agent(dog, question)
    return response

