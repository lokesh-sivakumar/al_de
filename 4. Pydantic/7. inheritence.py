# This is a comment to practice pull requests.



from pydantic import BaseModel, Field, computed_field
from typing import Optional, Dict, Any, List, Literal

class address(BaseModel):
    street: str = Field(..., description="Street address")
    city: str = Field(..., description="City")
    state: str = Field(..., description="State")
    country: str = Field(..., description="Country")
    zip: str = Field(..., description="ZIP code")

class personal_Info(BaseModel):
    name: str = Field(..., description="Full name")
    email: str = Field(..., description="Email address")
    phone: str = Field(..., description="Phone number")
    address: address = Field(..., description="Address")
    
pyd_ins = personal_Info(**{"name":"lokesh", "email":"lokesh@example", "phone":"1234567890", "address":address(**{"street":"123 Main St", "city":"Anytown", "state":"CA", "country":"USA", "zip":"12345"})})

print(pyd_ins)