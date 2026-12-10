
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

print("Testing Gemini GenerateContent API...")

try:
    response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Reply with exactly: Gemini is working!",
    config=types.GenerateContentConfig(
        temperature=0
    )
)

    print("SUCCESS!")
    print(response.text)

except Exception as error:
    print("ERROR TYPE:", type(error).__name__)
    print("ERROR DETAILS:", str(error))
