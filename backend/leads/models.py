from django.db import models


class Lead(models.Model):
    REELS_CHOICES = [
        ("1", "1 ролик"),
        ("5", "5 роликов (Контент-неделя)"),
        ("10", "10 роликов (Контент-месяц)"),
        ("other", "Пока не знаю"),
    ]
    STATUS_CHOICES = [
        ("new", "Новая"),
        ("in_work", "В работе"),
        ("done", "Закрыта"),
    ]

    name = models.CharField("Имя", max_length=100)
    phone = models.CharField("Телефон / WhatsApp", max_length=30)
    reels_count = models.CharField("Сколько роликов", max_length=10, choices=REELS_CHOICES, default="1")
    video_link = models.CharField("Ссылка на видео", max_length=300, blank=True)
    comment = models.TextField("Комментарий", max_length=1000, blank=True)
    status = models.CharField("Статус", max_length=10, choices=STATUS_CHOICES, default="new")
    created_at = models.DateTimeField("Создана", auto_now_add=True)

    class Meta:
        verbose_name = "Заявка"
        verbose_name_plural = "Заявки"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} — {self.phone}"
