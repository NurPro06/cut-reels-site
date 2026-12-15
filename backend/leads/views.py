import json
import re

from django.conf import settings
from django.http import FileResponse, JsonResponse
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_POST

from .models import Lead
from .telegram import send_lead_async

PHONE_RE = re.compile(r"(?:\+?996|0)?([0-9]{9})")


def clean_phone(phone):
    """Приводит номер к виду +996 700 123 456. Если номер не из Кыргызстана — None."""
    match = PHONE_RE.fullmatch(re.sub(r"[\s\-()]", "", phone))
    if not match:
        return None
    d = match.group(1)
    return f"+996 {d[:3]} {d[3:6]} {d[6:]}"


def text(data, key, limit):
    return str(data.get(key) or "").strip()[:limit]


@ensure_csrf_cookie
def index(request):
    """Отдаёт главную страницу сайта (фронтенд) и ставит csrf-cookie для формы."""
    return FileResponse(open(settings.SITE_DIR / "index.html", "rb"), content_type="text/html; charset=utf-8")


@require_POST
def create_lead(request):
    """Принимает заявку с формы, проверяет и сохраняет в базу данных."""
    try:
        data = json.loads(request.body.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        return JsonResponse({"error": "Неверный формат данных"}, status=400)
    if not isinstance(data, dict):
        return JsonResponse({"error": "Неверный формат данных"}, status=400)

    name = text(data, "name", 100)
    phone = clean_phone(text(data, "phone", 30))
    reels = text(data, "reels_count", 10)
    video_link = text(data, "video_link", 300)
    comment = text(data, "comment", 1000)

    if not name:
        return JsonResponse({"error": "Укажите имя"}, status=400)
    if not phone:
        return JsonResponse({"error": "Номер должен начинаться с +996, дальше 9 цифр"}, status=400)
    if reels not in dict(Lead.REELS_CHOICES):
        reels = "other"

    lead = Lead.objects.create(
        name=name, phone=phone, reels_count=reels, video_link=video_link, comment=comment
    )
    send_lead_async(lead)  # уведомление в Telegram
    return JsonResponse({"ok": True, "id": lead.id}, status=201)
