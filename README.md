Built an AI-powered backend service that generates test cases automatically from feature descriptions using LLMs.

It’s built using FastAPI, where the user sends a feature input, and the system uses a prompt-engineered pipeline to generate structured test cases via Gemini API.

The project is modularized into layers like request validation, prompt generation, and LLM service integration.


Architecture: 
Client (Swagger/Postman)
        ↓
FastAPI (main.py)
        ↓
Pydantic Model (request_model.py)
        ↓
Service Layer (llm_services.py)
        ↓
Prompt Layer (test_prompt.py)
        ↓
Gemini API
        ↓
Response → Back to user



## 🚀 Setup Instructions

### 1. Clone the repo
git clone <repo-url>
cd ai-test-case-generator

### 2. Create virtual environment
python3 -m venv venv

### 3. Activate venv
Mac/Linux:
source venv/bin/activate

Windows:
venv\Scripts\activate

### 4. Install dependencies
pip install -r requirements.txt

### 5. Add environment variables
Create a `.env` file:

GOOGLE_API_KEY=your_api_key_here

### 6. Run the server
uvicorn app.main:app --reload

### 7. Open Swagger
http://127.0.0.1:8000/docs