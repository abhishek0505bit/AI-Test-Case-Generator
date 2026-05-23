def generate_prompt(feature: str)-> str:
    return f"""
    You are a qa expert.
    Generate test cases for the following feature:

    {feature}

    Provide:
    - Positive Test Cases
    - Negative Test Cases
    - Edge Cases

    STRICTLY return response in JSON format ONLY.

    Format:

    {{
      "test_cases": {{
        "positive": [
          {{
            "id": "TC_001",
            "description": "string",
            "steps": ["step1", "step2"],
            "expected_result": "string"
          }}
        ],
        "negative": [],
        "edge": []
      }}
    }}

    Do NOT add ```json or any explanation.
    Only return pure JSON.
    """