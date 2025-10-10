from google import genai
from dotenv import load_dotenv
from google.genai import types
import os
from google.genai import types
from pydantic import BaseModel

load_dotenv()

class Recipe(BaseModel):
    recipe_name: str
    ingredients: list[str]

GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
LLM_MODEL = os.getenv('LLM_MODEL')
SYSTEM_PROMPT = os.getenv('SYSTEM_PROMPT')


client = genai.Client(api_key=GEMINI_API_KEY)
LLM_CONFIG = types.GenerateContentConfig(
    system_instruction=SYSTEM_PROMPT
)


while True:
    user_query = input('Please Ask Question...')
    if user_query == 'exit':
        break
    response = client.models.generate_content(
        # config=LLM_CONFIG,
         config={
            "response_mime_type": "application/json",
            "response_schema": list[Recipe],
        },
        model=LLM_MODEL, 
        contents=user_query
    )
    print(response.text)

