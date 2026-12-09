
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

try:
    client = genai.Client(api_key=api_key)

    print("Connecting to Gemini 3.5 Flash Lite...")

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Explain what a healthcare assistant does in two sentences."
    )

    print("\nSUCCESS! Gemini is working.")
    print(response.text)

except Exception as e:
    print("\nERROR:")
    print(repr(e))
