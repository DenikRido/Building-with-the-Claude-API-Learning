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

def add_user_message(messages,text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)

def add_assistant_message(messages,text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)


# def chat(messages, system = None, temperature = 1.0):
#     params = {
#         "model" : model,
#         "max_tokens" : 5000,
#         "messages" : messages,
#         "temperature" : temperature
#     }

#     if system:
#         params["system"] = system

#     message = client.messages.create(**params)

#     if message.stop_reason == "max_tokens":
#         raise RuntimeError("Increase max_tokens or shorten the prompt.")

    
#     return message

# messages = []

# system_prompt = """
# You are a patient math tutor.
# Do not directly answer a student's questions.
# Guide them to a solution step by step.
# """

# add_user_message(messages,"what is algebra")

# answer = chat(messages,system_prompt,temperature = 0.90)

# response = ""

# for block in answer.content:
#     if block.type == "text":
#         response += block.text


# add_assistant_message(messages,response)

# print(messages)


#Learning Stream to display the created words immediately chunk by chunk

messages = []

add_user_message(messages,"generate a para about fake data")

# Method A

# stream = client.messages.create(
#     model = model,
#     max_tokens = 2000,
#     messages = messages,
#     stream = True
# )

# for event in stream:
#     print(event)


# Method B

with client.messages.stream(
    model = model,
    max_tokens = 2000,
    messages = messages,
) as stream:
    for text in stream.text_stream:
        print(text, end = "", flush = True)