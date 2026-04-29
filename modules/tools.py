from langchain.tools import tool
from datetime import datetime



@tool
def get_current_time() -> str:
    '''
    获取当前时间,当用户提问涉及到时间时可以考虑调用。
    '''
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


