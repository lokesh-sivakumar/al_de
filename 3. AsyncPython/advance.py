import asyncio
import time

async def process1():
    print("Start processing 1")
    await asyncio.sleep(3)
    print("End processing 1") 
    
async def process2():
    print("Start processing 2")
    await asyncio.sleep(3)
    print("End processing 2") 
    
async def main():
    # Event Loop begins
    # await process1()
    # await process2()
    
    tasks = await asyncio.gather(process1(),process2())
    
    print("Task completed ...!")
    
asyncio.run(main())