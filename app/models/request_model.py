from pydantic import BaseModel

#TestCaseRequest class inherits BaseModel, which is a class provided by the Pydantic library. This class is used to define
#the structure of the data that will be received in the request body when generating test cases. 
# It has one attribute, feature_description, which is a string that describes the feature for which test cases 
# need to be generated.
class TestCaseRequest(BaseModel):
    feature_description:str
