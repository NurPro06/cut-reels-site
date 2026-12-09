"""python manage.py tg_chat_id — находит ваш chat_id и записывает его в .env.

Перед запуском напишите своему боту в Telegram любое сообщение (например, /start).
"""
from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from leads.telegram import _call


class Command(BaseCommand):
    help = "Находит chat_id по последнему сообщению боту и сохраняет его в .env"

    def handle(self, *args, **opts):
        res = _call("getUpdates", {"timeout": 0})
        if not res.get("ok"):
            raise CommandError(f"Telegram: {res.get('description')}")
        chats = [u["message"]["chat"] for u in res["result"] if "message" in u]
        if not chats:
            raise CommandError("Сообщений нет. Напишите боту /start и запустите команду снова.")
        chat = chats[-1]
        chat_id = str(chat["id"])
        env = settings.BASE_DIR / ".env"
        lines = [l for l in env.read_text(encoding="utf-8").splitlines() if not l.startswith("TELEGRAM_CHAT_ID=")]
        lines.append(f"TELEGRAM_CHAT_ID={chat_id}")
        env.write_text("\n".join(lines) + "\n", encoding="utf-8")
        name = chat.get("first_name") or chat.get("title") or ""
        self.stdout.write(self.style.SUCCESS(f"chat_id для «{name}» сохранён в .env"))
