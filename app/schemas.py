from pydantic import BaseModel

class UserLogin(BaseModel):
    name: str
    password: str

class AssignmentOut(BaseModel):
    giver: str
    recipient: str