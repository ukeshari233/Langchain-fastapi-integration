# Input Schema
from config.configs import BaseModel,Field 
class UserInput(BaseModel):
    query: str = Field(..., min_length=1)