from pydantic import BaseModel

class TestCaseRequest(BaseModel):
    feature_description:str
