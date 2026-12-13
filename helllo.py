import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

response = client.chat.completions.create(
    model="openrouter/free",
    max_tokens=300,
    messages=[
        {'role':'system', 'content': 'You are a strict security expert. Answer breiefly'},
        {'role':'user', 'content': "In 3 sectences what is an AI"}
    ]
)
print(response)

print(response.choices[0].message.content)
print("\n Tokens Used:", response.usage.prompt_tokens, "in /", response.usage.completion_tokens, "Out")

