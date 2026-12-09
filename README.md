# CUT — сайт для монтажа Reels и Shorts

Лендинг видеомонтажёра из Бишкека: монтаж вертикальных роликов для Reels, TikTok и YouTube Shorts.
Клиент смотрит услуги и цены, оставляет заявку на сайте — заявка сохраняется в базу и сразу приходит в Telegram.

## Что внутри

| Часть | Технологии | Что делает |
|---|---|---|
| Фронтенд | HTML, CSS, JavaScript (один файл `index.html`) | Сам сайт: услуги, «Было → Стало», форматы, цены, FAQ, форма заявки |
| Бэкенд | Python, Django 5.1 | Принимает заявку с формы, проверяет поля, сохраняет в базу |
| База данных | SQLite | Хранит заявки, их видно в админке Django |
| Уведомления | Telegram Bot API | Каждая новая заявка приходит сообщением в Telegram |

## Структура

```
сайт-монтаж/
├── index.html            — сайт (фронтенд)
├── server.js             — простой локальный сервер для просмотра без бэкенда
└── backend/              — Django-бэкенд
    ├── manage.py
    ├── requirements.txt
    ├── .env.example      — пример настроек (без секретов)
    ├── config/           — настройки и адреса (urls)
    └── leads/            — приложение «Заявки»
        ├── models.py     — таблица заявок
        ├── views.py      — приём заявки с формы (POST /api/zayavka/)
        ├── admin.py      — заявки в админке
        └── telegram.py   — отправка заявки в Telegram
```

## Как запустить у себя

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate          # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
copy .env.example .env          # затем впишите свои значения в .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 8000
```

Сайт: http://localhost:8000 · Админка с заявками: http://localhost:8000/admin/

### Подключить Telegram

1. Создайте бота у @BotFather и вставьте токен в `.env` (`TELEGRAM_BOT_TOKEN`).
2. Напишите боту `/start`.
3. Выполните `python manage.py tg_chat_id` — команда сама запишет `TELEGRAM_CHAT_ID` в `.env`.

## Безопасность

Файл `.env` (токен бота, секретный ключ Django, пароль админки) и база `db.sqlite3` с заявками
**не загружаются** в репозиторий — они перечислены в `.gitignore`.

---

Связаться: [WhatsApp +996 508 081 889](https://wa.me/996508081889)
