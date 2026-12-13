import asyncio

async def hello():
    print("Message sent to the user")

    for i in range(10):
        dots = "." * (i % 4)

        print(f"\rUser is typing{dots}   ", end="", flush=True)

        await asyncio.sleep(0.5)

    print("\rUser: Hey! How are you?  ")


async def user():

    task = asyncio.create_task(hello())

    print("waiting for the order confirmation")

    await task 

    print("Done")

asyncio.run(user())




import asyncio

async def send_message(user, message):
    print(f"{user}: Sending message...")

    await asyncio.sleep(2)

    print(f"{user}: {message}")


async def main():
    await send_message("Rahul", "Hey Vedant!")

    await send_message("Vedant", "Hello Rahul!")

    await send_message("Rahul", "How are you?")


asyncio.run(main())