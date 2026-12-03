import os
from anthropic import Anthropic
from dotenv import load_dotenv




load_dotenv()
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
ANTHROPIC_BASE_URL = os.getenv("ANTHROPIC_BASE_URL")

client = Anthropic(
    api_key=ANTHROPIC_API_KEY,
    base_url= ANTHROPIC_BASE_URL,
)

model = "qwen3.5:4b"

def user_message(messages,text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)

def assistant_message(messages,text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)


def chat(messages):
    message = client.messages.create(
        model=model,
        max_tokens=2000,  # reasoning models use tokens for thinking too
        messages = messages
    )
    return message

messages = []

user_message(messages,"What is quantum computing? Answer in one sentence")

answer = chat(messages)
response = answer.content[-1].text

print(response)

assistant_message(messages,response)

print(messages)