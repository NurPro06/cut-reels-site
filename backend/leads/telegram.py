"""Отправка уведомлений о заявках в Telegram.

Токен бота и chat_id берутся из файла backend/.env (переменные TELEGRAM_BOT_TOKEN
и TELEGRAM_CHAT_ID) — в коде их нет.
"""
import html
import json
import logging
import os
import threading
import urllib.error
import urllib.parse
import urllib.request

log = logging.getLogger(__name__)

API = "https://api.telegram.org/bot{token}/{method}"


def _call(method, params, timeout=30):
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    if not token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN не задан в .env")
    data = urllib.parse.urlencode(params).encode()
    req = urllib.request.Request(API.format(token=token, method=method), data=data)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def format_lead(lead):
    e = lambda s: html.escape(str(s or "—"))
    lines = [
        "🎬 <b>Новая заявка с сайта CUT</b>",
        "",
        f"👤 <b>Имя:</b> {e(lead.name)}",
        f"📞 <b>Телефон:</b> {e(lead.phone)}",
    ]
    if lead.reels_count != "other":
        lines.append(f"🎞 <b>Роликов:</b> {e(lead.get_reels_count_display())}")
    if lead.video_link:
        lines.append(f"🔗 <b>Видео:</b> {e(lead.video_link)}")
    if lead.comment:
        lines.append(f"💬 <b>Комментарий:</b> {e(lead.comment)}")
    lines.append("")
    lines.append(f"🕒 {lead.created_at.astimezone().strftime('%d.%m.%Y %H:%M')}")
    return "\n".join(lines)


def send_lead(lead):
    chat_id = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    if not chat_id:
        log.warning("TELEGRAM_CHAT_ID не задан — уведомление не отправлено")
        return
    try:
        res = _call("sendMessage", {
            "chat_id": chat_id,
            "text": format_lead(lead),
            "parse_mode": "HTML",
            "disable_web_page_preview": "true",
        })
        if not res.get("ok"):
            log.error("Telegram ответил ошибкой: %s", res.get("description"))
        else:
            log.info("Заявка #%s отправлена в Telegram", lead.id)
    except (urllib.error.URLError, OSError, RuntimeError) as exc:
        log.error("Не удалось отправить заявку #%s в Telegram: %s", lead.id, exc)


def send_lead_async(lead):
    """Отправляем в фоне, чтобы посетитель сайта не ждал ответа Telegram."""
    threading.Thread(target=send_lead, args=(lead,), daemon=True).start()
