from modules.llm import create_qwen
from modules.prompts import get_prompt
from modules.tools import get_current_time
from langchain.agents import create_agent


def create_easy_agent(model_name: str = None, temperature: float = None, name: str = None):
    llm = create_qwen(model_name, temperature)
    prompt = get_prompt(name)
    easy_agent = create_agent(
        model=llm,
        tools=[get_current_time],
        #        tools=[],
        system_prompt=prompt
    )

    return easy_agent


def create_watch_dog(model_name: str = None, ):
    llm = create_qwen(model_name, 0)
    prompt = get_prompt("watch_dog")
    watch_dog = create_agent(
        model=llm,
        tools=[],
        system_prompt=prompt
    )

    return watch_dog
