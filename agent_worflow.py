from email import message
from dotenv import load_dotenv
import os
from google import genai

load_dotenv(override=True)

client = genai.Client()

message = [{"role": "user", "parts": [{"text": "hello! are you do you know me?"}]}]

response = client.models.generate_content(
    model="gemini-3-flash-preview", contents=message
)

print(response.text)