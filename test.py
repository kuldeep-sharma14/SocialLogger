from google import genai
from dotenv import load_dotenv
from google.genai import types
# from dotenv import dotenv_values
import os
load_dotenv() 
# config = dotenv_values('.env')
# print(config['GEMINI_API_KEY'])

geminiApiKey = os.getenv('GEMINI_API_KEY')
geminiModel = os.getenv('LLM_MODEL')
systemPrompt = os.getenv('LLM_PROMPT')

client = genai.Client(api_key = geminiApiKey)
systemInstruction = types.GenerateContentConfig(
    system_instruction=systemPrompt
)

while True:
    userQuery = input('Please Enter Your Query = ')
    
    response = client.models.generate_content(
            config=systemInstruction,
            model = geminiModel,
            contents = userQuery,
        )
    
    if userQuery == 'exit':
        break
    
    print(response.text)