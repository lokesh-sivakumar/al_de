from pydantic import BaseModel, Field, computed_field
from typing import Optional, Dict, Any, List, Literal

class input(BaseModel):
    
    query : str = Field (..., description = "query")
    
class output(BaseModel):
    
    query : str = Field (..., description = "query")
    result : str = Field (..., description  = "this is result")
    
def process_data(p_input:input) -> output:
    
    input_query = p_input.query
    result = "hello world"
    
    pyd_output = output(**{"query":p_input.query, "result":result})
    return pyd_output

input_query = input(**{"query" :  "how are you ?"})
response = process_data(input_query)
print(response)

print("----------------------------------")
# serialization
print(response.model_dump())

print("----------------------------------")
