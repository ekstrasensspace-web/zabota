from telethon import TelegramClient
from telethon.tl.types import User, Chat, Channel
import json, asyncio

api_id = 38207522
api_hash = '18e5aa905dfe2ea01013bf2e220fd7a3'

async def export_all():
    async with TelegramClient('session', api_id, api_hash) as client:
        result = []
        async for dialog in client.iter_dialogs():
            entity = dialog.entity
            if isinstance(entity, User):
                chat_type = 'private'
            elif isinstance(entity, Chat):
                chat_type = 'group'
            elif isinstance(entity, Channel):
                chat_type = 'channel' if entity.broadcast else 'supergroup'
            else:
                chat_type = 'unknown'
            print(f"[{chat_type}] {dialog.name} — выгружаю...")
            messages = []
            async for msg in client.iter_messages(dialog, limit=None):
                if not msg.text:
                    continue
                messages.append({
                    'id': msg.id,
                    'date': msg.date.isoformat(),
                    'sender_id': msg.sender_id,
                    'sender_name': getattr(msg.sender, 'first_name', '') if msg.sender else '',
                    'text': msg.text,
                    'is_outgoing': msg.out
                })
            if not messages:
                continue
            result.append({
                'chat_type': chat_type,
                'chat_name': dialog.name,
                'chat_id': dialog.id,
                'message_count': len(messages),
                'messages': messages
            })
    with open('all_dialogs.json', 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    summary = [{'chat_type': d['chat_type'], 'chat_name': d['chat_name'], 'message_count': d['message_count']} for d in result]
    with open('summary.json', 'w', encoding='utf-8') as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    print(f"\nГотово! Выгружено {len(result)} чатов")

asyncio.run(export_all())
