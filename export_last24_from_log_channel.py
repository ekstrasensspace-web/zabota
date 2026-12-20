from telethon import TelegramClient
from telethon.errors import UserAlreadyParticipantError
from telethon.tl.functions.messages import ImportChatInviteRequest
from datetime import datetime, timedelta, timezone
import asyncio
import os

api_id = 38207522
api_hash = "18e5aa905dfe2ea01013bf2e220fd7a3"

LOG_CHAT_ID = -5086804302
LOG_INVITE_HASH = "VsvedjBxczRkNDhi"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_FILE = os.path.join(BASE_DIR, "dialogs_last_24h.txt")


async def main():
    cutoff = datetime.now(timezone.utc) - timedelta(hours=24)
    async with TelegramClient(os.path.join(BASE_DIR, "session"), api_id, api_hash) as client:
        entity = None
        try:
            await client(ImportChatInviteRequest(LOG_INVITE_HASH))
            print("Зашла в канал мониторинга по invite-ссылке")
        except UserAlreadyParticipantError:
            pass
        except Exception as e:
            print(f"Не удалось зайти по invite-ссылке: {e}")

        try:
            entity = await client.get_entity(LOG_CHAT_ID)
        except Exception:
            async for dialog in client.iter_dialogs():
                if str(dialog.id) == str(LOG_CHAT_ID):
                    entity = dialog.entity
                    break
        if entity is None:
            print(f"Не нашла канал/чат с id {LOG_CHAT_ID} в Telethon-сессии")
            return

        rows = []
        async for msg in client.iter_messages(entity, limit=None):
            if not msg.date or msg.date < cutoff:
                break
            if not msg.text:
                continue
            rows.append(msg)

    rows.reverse()
    lines = [
        "=== Диалоги из канала мониторинга за последние 24 часа ===",
        f"Период UTC: {cutoff.isoformat()} — {datetime.now(timezone.utc).isoformat()}",
        f"Всего сообщений: {len(rows)}",
        "",
    ]
    for msg in rows:
        lines.append("─" * 80)
        lines.append(f"[{msg.date.isoformat()}] message_id={msg.id}")
        lines.append(msg.text)
        lines.append("")

    with open(OUT_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Готово: {OUT_FILE}")
    print(f"Сообщений: {len(rows)}")


asyncio.run(main())
