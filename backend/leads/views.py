import json
import re

from django.conf import settings
from django.http import FileResponse, JsonResponse
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_POST

from .models import Lead
from .telegram import send_lead_async

PHONE_RE = re.compile(r"^\+?[\d\s\-()]{7,20}$")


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

    name = str(data.get("name", "")).strip()[:100]
    phone = str(data.get("phone", "")).strip()[:30]
    reels = str(data.get("reels_count", "1"))
    video_link = str(data.get("video_link", "")).strip()[:300]
    comment = str(data.get("comment", "")).strip()[:1000]

    if not name:
        return JsonResponse({"error": "Укажите имя"}, status=400)
    if not PHONE_RE.match(phone):
        return JsonResponse({"error": "Проверьте номер телефона"}, status=400)
    if reels not in dict(Lead.REELS_CHOICES):
        reels = "other"

    lead = Lead.objects.create(
        name=name, phone=phone, reels_count=reels, video_link=video_link, comment=comment
    )
    send_lead_async(lead)  # уведомление в Telegram
    return JsonResponse({"ok": True, "id": lead.id}, status=201)
