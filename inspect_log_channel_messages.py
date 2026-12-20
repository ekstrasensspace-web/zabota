from telethon import TelegramClient
import asyncio
import os

api_id = 38207522
api_hash = "18e5aa905dfe2ea01013bf2e220fd7a3"
LOG_CHAT_ID = -5086804302
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


async def main():
    async with TelegramClient(os.path.join(BASE_DIR, "session"), api_id, api_hash) as client:
        entity = await client.get_entity(LOG_CHAT_ID)
        print(f"title={getattr(entity, 'title', None)!r} id={getattr(entity, 'id', None)!r}")
        count = 0
        async for msg in client.iter_messages(entity, limit=10):
            count += 1
            text = (msg.text or "").replace("\n", " ")[:300]
            print(f"{msg.id} | {msg.date.isoformat()} | {text}")
        print(f"shown={count}")


asyncio.run(main())
