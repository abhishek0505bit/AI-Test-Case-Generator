def generate_prompt(feature: str)-> str:
    return f"""
    You are a qa expert.
    Generate test cases for the following feature:

    {feature}

    Provide:
    - Positive Test Cases
    - Negative Test Cases
    - Edge Cases

    Format Response in JSON
    """