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

model = "Qwen3.5-4B-GGUF"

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

# add_user_message(messages,"what is algebra in 1 sentence just 1 sentence")

# answer = chat(messages,system_prompt)

# response = ""

# for block in answer.content:
#     if block.type == "text":
#         response += block.text


# add_assistant_message(messages,response)

# print(messages)


#Learning Stream to display the created words immediately chunk by chunk

# messages = []

# add_user_message(messages,"generate a para about fake data")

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

# with client.messages.stream(
#     model = model,
#     max_tokens = 2000,
#     messages = messages,
# ) as stream:
#     for text in stream.text_stream:
#         print(text, end = "", flush = True)

# JSON structured data

# import json

def chat(messages, system = None, temperature = 1.0, stop_sequence = []):
    params = {
        "model" : model,
        "max_tokens" : 5000,
        "messages" : messages,
        "temperature" : temperature
    }

    if system:
        params["system"] = system
    if stop_sequence:
        params["stop_sequences"] = stop_sequence

    message = client.messages.create(**params)

    if message.stop_reason == "max_tokens":
        raise RuntimeError("Increase max_tokens or shorten the prompt.")

    
    text = "".join(block.text for block in message.content if block.type == "text")
    if not text.strip():
        raise RuntimeError(f"No text returned (stop reason: {message.stop_reason})")
    return text


# messages = []

# add_user_message(messages,"generate a very short event bridge rule as json")

# add_assistant_message(messages,"'''json")

# response_text = chat(messages, stop_sequence = ["'''"])

# text = ""

# for txt in response_text.content:
#     if txt.type == "text":
#         text += txt.text

# clean_json = json.loads(text.strip())

# print(clean_json)