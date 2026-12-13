import asyncio

async def bank(user):
    print(f"{user}: sending...")

    await asyncio.sleep(2)

    print("sent")

async def balance():

    await bank("vedant")

asyncio.run(balance())    