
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