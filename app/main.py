from fastapi import FastAPI
from app.models.request_model import TestCaseRequest
from app.prompts.test_prompt import generate_prompt
from app.services.llm_services import generate_test_cases

app = FastAPI()

@app.get("/")
def home():
    return {"message": "AI test Generator Running"}

@app.post("/generate-testcass")
def generate_test_case(request:TestCaseRequest):
    result = generate_test_cases(request.feature_description)
    return {"test cases": result}