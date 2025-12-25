from pydantic import BaseModel, Field

class input(BaseModel):
    
    x : int = Field(... , description = "this is x")
    # y : str = Field(... , description = "this is y")
    y : str = Field(default="lokesh")
    
# my_inp = input(x = 10, y = "hello")

my_inp = input(**{"x" : 10})

print(my_inp)

def main (para1:input):
    
    print("hi lokesh")
    
main(my_inp)

