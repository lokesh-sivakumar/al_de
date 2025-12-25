from pydantic import BaseModel, Field, EmailStr, field_validator
from typing import Optional, Dict, Any, List, Literal

class personal_info(BaseModel):
    
    name: str = Field(..., min_length=2, max_length=50, description="Full name of the person")
    age: int | None = Field(..., ge=0, description="Age of the person")
    email: str = Field(..., description="Email address of the person")
    
    @field_validator('email')
    def validate_email(cls, value):
        if '@' not in value or '.com' not in value:
            raise ValueError('Invalid email address')
        elif '.com' not in value:
            return value + '.com'
        else:
            return value
    
pyd_ins = personal_info(**{"name":"lokesh", "age":24, "email":"lokesh@example"})

print(pyd_ins)
