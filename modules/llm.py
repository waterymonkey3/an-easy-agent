from config import get_api_key, get_api_url
from langchain_community.chat_models.tongyi import ChatTongyi

api_key = get_api_key()
api_url = get_api_url()


def create_qwen(model_name: str = None, temperature: float = None):
    return ChatTongyi(
        model=model_name or "qwen-flash",
        temperature=temperature or 0.3,
        dashscopebase_url=api_url,
        dashscope_api_key=api_key
    )
