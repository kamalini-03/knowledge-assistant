import os
from dotenv import load_dotenv
from google import genai

# Loading the environment variables from the .env file
load_dotenv()

# Getting the Gemini API key from the environment
api_key = os.getenv("GEMINI_API_KEY")

# Creating the Gemini client
client = genai.Client(api_key=api_key)


def generate_answer(prompt: str) -> str:
    """
    Send a prompt to Gemini and return the generated answer.
    """

    # Sending the prompt to the Gemini model
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    # Returns the generated answer
    return response.text