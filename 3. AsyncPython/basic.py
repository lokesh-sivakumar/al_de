import asyncio
import time

async def process1():
    print("Start processing 1")
    await asyncio.sleep(6)
    result = await process2()
    print("End processing 1") 
    print(f"result : {result}")
    

async def process2():
    print("Start processing 2")
    await asyncio.sleep(6)
    print("End processing 2") 
    return "process 2 completed"
    
# Event Loop begins
asyncio.run(process1())
