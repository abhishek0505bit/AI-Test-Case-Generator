import os
import google.generativeai as genai
from dotenv import load_dotenv
from app.prompts.test_prompt import generate_prompt

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

def generate_test_cases(feature: str):
    prompt = generate_prompt(feature)
    # list of models
    # for model in genai.list_models():
    #     print(model.name, " -> ", model.supported_generation_methods)
    response = model.generate_content(prompt)

    return response.text