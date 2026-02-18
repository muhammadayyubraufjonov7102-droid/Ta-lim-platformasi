from pydantic import BaseModel
from datetime import datetime


class SignUp(BaseModel):
    username: str
    password: str
    
class Login(BaseModel):
    username: str
    password: str
    
class UserResponse(BaseModel):
    id: int
    username: str
    create_at: datetime
    
class LoggedUser(BaseModel):
    user_id: int
    model_config = {
        "from_attributes": True
    }
    
    
class LoginResponse(BaseModel):
    access_toke: str
    