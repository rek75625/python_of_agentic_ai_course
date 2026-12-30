import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# To Access an
client = OpenAI(
    base_url=os.getenv("FREEAI_BASE_URL"),
    api_key=os.getenv("OPEN_AI_API_KEY"),
)

"""

def myChatbot(user_message:str)-> str:
    response = client.chat.completions.create(
        model="auto",
        messages=[{"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": user_message}]
    ) 
    return response.choices[0].message.content


prompt = input("Enter your prompt here..... ")
result = myChatbot(prompt)
print(result)

"""

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get current weather for a city",
            "parameters": {
                "type": "object",
                "properties": {"city": {"type": "string", "description": "City name"}},
                "required": ["city"],
            },
        },
    }
]


def agent(user_message: str) -> str:
    response = client.chat.completions.create(
        model="auto",
        messages=[
            {"roll": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": user_message},
        ],
        tools=tools,
    )

    return response.choices[0].message.content
