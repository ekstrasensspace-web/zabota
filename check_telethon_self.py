from telethon import TelegramClient
import asyncio
import os

api_id = 38207522
api_hash = "18e5aa905dfe2ea01013bf2e220fd7a3"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


async def main():
    async with TelegramClient(os.path.join(BASE_DIR, "session"), api_id, api_hash) as client:
        me = await client.get_me()
        print({
            "id": me.id,
            "first_name": me.first_name,
            "last_name": me.last_name,
            "username": me.username,
            "phone": me.phone,
        })


asyncio.run(main())
