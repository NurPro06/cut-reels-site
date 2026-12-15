import json
from unittest.mock import patch

from django.test import TestCase

from .models import Lead


@patch("leads.views.send_lead_async")  # в тестах ничего не уходит в Telegram
class CreateLeadTests(TestCase):
    good = {"name": "Тест", "phone": "+996 700 000 000", "comment": "Кофейня"}

    def send(self, data):
        body = data if isinstance(data, str) else json.dumps(data)
        return self.client.post("/api/zayavka/", body, content_type="application/json")

    def test_good_lead_is_saved(self, notify):
        self.assertEqual(self.send(self.good).status_code, 201)
        self.assertEqual(Lead.objects.get().reels_count, "other")
        notify.assert_called_once()

    def test_bad_requests_are_rejected(self, notify):
        cases = ["", "[]", "null", '"текст"', {}, {**self.good, "name": "  "}, {**self.good, "name": None}]
        phones = ["", "абвгд", "позвоните 123456789", "-------", "12345", "1" * 30, None,
                  "+7 701 123 45 67", "+996", "+996 700 12", "+996 700 123 4567"]
        for case in cases + [{**self.good, "phone": p} for p in phones]:
            with self.subTest(case=case):
                self.assertEqual(self.send(case).status_code, 400)
        self.assertEqual(Lead.objects.count(), 0)
        notify.assert_not_called()

    def test_phone_formats(self, notify):
        for phone in ["0700 12-34-56", "(0700) 123456", "+996700123456", "996700123456", "700123456"]:
            with self.subTest(phone=phone):
                self.assertEqual(self.send({**self.good, "phone": phone}).status_code, 201)
                self.assertEqual(Lead.objects.latest("id").phone, "+996 700 123 456")

    def test_get_is_not_allowed(self, notify):
        self.assertEqual(self.client.get("/api/zayavka/").status_code, 405)
