from modules.agent import create_easy_agent
from modules.action import invoke_agent,ask_agent





if __name__ == "__main__":
    agent = create_easy_agent()
    questions = [
        "你是谁？",
        "现在几点？",
        "今天什么天气？"
    ]
    print(questions)
    for q in questions:
        print(f"\n用户：{q}")
        response = ask_agent(agent, q)
        print(f"助手：{response}")
