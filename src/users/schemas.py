from typing import Optional
from pydantic import BaseModel, EmailStr



class UserOrgCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    organization: str
    
    
class UserLogin(BaseModel):
    email: EmailStr
    password: str