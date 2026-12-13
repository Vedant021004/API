# import asyncio

# async def hello():
#     print("Hello")

#     await asyncio.sleep(3)

#     print("Bye")

# asyncio.run(hello())


import asyncio

async def tim():
    print("Message sent to Tim")
    await asyncio.sleep(5)
    print("Tim replied")

async def main():

    task = asyncio.create_task(tim())

    print("Now messaging Rahul")

    await task

    print("Done")

asyncio.run(main())


