from openai import OpenAI
from dotenv import load_dotenv
import os

from ai.prompt import build_messages

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://api.openai.com/v1"
)


def ask_openai(user_name, message, memory=None, mood="happy", favor=0):
    messages = build_messages(user_name, message, memory, mood, favor)

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=messages,
        temperature=0.8
    )

    return response.choices[0].message.content