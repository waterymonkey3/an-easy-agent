from langchain_core.messages import HumanMessage





def invoke_agent(agent, question: str) -> str:
    response = agent.invoke({"messages": [HumanMessage(content=question)]})
    return response

def ask_agent(agent, question: str) -> str:
    response = invoke_agent(agent, question)
    return response['messages'][-1].content