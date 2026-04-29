import os
from dotenv import load_dotenv


def get_api_key():
    load_dotenv()
    api_key = os.getenv("DASHSCOP_API_KEY")
    return api_key

def get_api_url():
    load_dotenv()
    api_url = os.getenv("DASHSCOP_API_BASE")
    return api_url