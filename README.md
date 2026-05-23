

# 🤖 AI-Powered Test Case Generator

An AI-driven backend service built with **FastAPI** that automatically transforms software feature descriptions into structured, high-quality QA test cases using the **Gemini API**.

The system leverages a modular, layered architecture and a prompt-engineered pipeline to ensure reliable, structured outputs from the LLM, making it an excellent tool for accelerating the QA lifecycle.

---

## 🏗️ Architecture Flow

The project is strictly modularized into distinct layers—separating request validation, core business logic, prompt engineering, and external API integration.

```text
Client (Swagger / Postman)
          │
          ▼
   FastAPI Layer (`main.py`)
          │
          ▼
Pydantic Validation (`request_model.py`)
          │
          ▼
   Service Layer (`llm_services.py`)
          │
          ▼
    Prompt Layer (`test_prompt.py`)
          │
          ▼
      Gemini API
          │
          ▼
 [Structured JSON Response] ──► Client

```

### 📁 Layer Breakdown

* **API Layer (`main.py`)**: Handles the HTTP endpoints, routing, and framework execution.
* **Validation Layer (`request_model.py`)**: Uses Pydantic models to guarantee strict type-checking and schema validation for incoming feature requests.
* **Service Layer (`llm_services.py`)**: Manages the integration logic, payload structuring, and communication with the Google Gemini API.
* **Prompt Layer (`test_prompt.py`)**: Standardizes the context, constraints, and instructions fed to the LLM to yield deterministic, high-quality test cases.

---

## 🛠️ Tech Stack

* **Framework:** [FastAPI](https://fastapi.tiangolo.com/) (Asynchronous, high-performance Python web framework)
* **Validation:** [Pydantic](https://www.google.com/search?q=https://docs.pydantic.dev/) (Data validation and settings management)
* **LLM Integration:** Google GenAI / Gemini API
* **Server:** Uvicorn (ASGI server implementation)

---

## 🚀 Setup Instructions

Follow these steps to get the application up and running locally.

### 1. Clone the Repository

```bash
git clone <repo-url>
cd ai-test-case-generator

```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv

```

### 3. Activate the Virtual Environment

* **Mac/Linux:**
```bash
source venv/bin/activate

```


* **Windows:**
```bash
venv\Scripts\activate

```



### 4. Install Dependencies

```bash
pip install -r requirements.txt

```

### 5. Configure Environment Variables

Create a `.env` file in the root directory of the project and add your Gemini API credentials:

```env
GOOGLE_API_KEY=your_api_key_here

```

### 6. Run the Server

Start the local development server using Uvicorn:

```bash
uvicorn app.main:app --reload

```

---

## 🚦 API Documentation & Usage

Once the server is running, you can interact with the API directly from your browser.

* **Interactive Swagger UI:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
* **Alternative ReDoc:** [http://127.0.0.1:8000/redoc](https://www.google.com/search?q=http://127.0.0.1:8000/redoc)

### Sample Request Payload (POST `/generate-test-cases`)

```json
{
  "feature_description": "User login functionality with two-factor authentication (2FA). Users should be able to log in with valid credentials and then be prompted to enter a 6-digit TOTP token sent to their authenticator app."
}

```

### Sample Response

```json
{
    "test_cases": {
      "positive": [
        {
          "id": "TC_001",
          "description": "Verify user can log in with valid, registered email and password.",
          "steps": [
            "Navigate to the login page.",
            "Enter a valid, registered email address in the 'Email' field.",
            "Enter the correct password in the 'Password' field.",
            "Click the 'Login' button."
          ],
          "expected_result": "User is successfully logged in and redirected to the dashboard/home page."
        },
  ], 
  {".... and so on"}
}
}
```