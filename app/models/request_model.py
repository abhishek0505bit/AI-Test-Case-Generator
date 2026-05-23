from pydantic import BaseModel

class TestCaseRequest(BaseModel):
    feature:str
    