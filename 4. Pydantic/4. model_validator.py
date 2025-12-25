from pydantic import BaseModel, Field, EmailStr, field_validator, model_validator
from typing import Optional, Dict, Any, List, Literal

class api_auth(BaseModel):
    
    email: str = Field(..., description="Email address of tha api")
    password: str = Field(..., description="password for an api")
    confirm_password: str = Field(..., description="confirm password for an api")
    
    @model_validator(mode='after')
    def validate_password(cls, value):
        
        if value.password != value.confirm_password:
            raise ValueError('Passwords do not match')
        return value
        
    
    
pyd_ins = api_auth(**{"email":"lokesh@example", "password":"123456", "confirm_password":"123456"})

print(pyd_ins)

print('email:', pyd_ins.email)