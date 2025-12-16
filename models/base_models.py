from pydantic import BaseModel

class LogOutMessage(BaseModel):
    message: str

class DoubleLogoutMessage(BaseModel):
    message: str
    error: str
    statusCode: int