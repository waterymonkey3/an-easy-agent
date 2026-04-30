from modules.agent import create_easy_agent
from modules.action import invoke_agent, ask_agent, watch_dog





if __name__ == "__main__":
    agent = create_easy_agent()
    while 1:
        print(f"\n用户：")
        q = input()

        if q == "exit":
            break
        else:
            response0 = watch_dog(q)
            print(response0)
            if response0 == "0":
                print(f"助手：无法回答该问题")
            else:
                response = ask_agent(agent, q)
                print(f"助手：{response}")

