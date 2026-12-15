# CUT — landing page for a Reels & Shorts video editor

**Demo project:** a sample landing page for a video editor (Reels, TikTok, YouTube Shorts). No editing services are offered.
Visitors who want a similar website leave a request; the request is saved to a database and arrives in Telegram right away.

**Live:** https://cut-reels-site.vercel.app

<p>
  <img src="docs/desktop.png" width="72%" alt="CUT landing page on desktop" />
  <img src="docs/mobile.png" width="25%" alt="CUT landing page on a phone" />
</p>

![HTML](https://img.shields.io/badge/HTML-E34F26?style=flat&logo=html5&logoColor=white)
![CSS](https://img.shields.io/badge/CSS-1572B6?style=flat&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat&logo=javascript&logoColor=black)
![Django](https://img.shields.io/badge/Django%205.1-092E20?style=flat&logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat&logo=sqlite&logoColor=white)
![Telegram](https://img.shields.io/badge/Telegram%20Bot-26A5E4?style=flat&logo=telegram&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-000000?style=flat&logo=vercel&logoColor=white)

## What's inside

| Part | Tech | What it does |
|---|---|---|
| Front end | HTML, CSS, JavaScript (one `index.html`) | The site: services, before → after, formats, prices, FAQ, request form with live subtitles in the hero |
| Back end | Python, Django 5.1 | Takes the form request, validates the fields, saves it |
| Database | SQLite | Stores requests, visible in the Django admin |
| Notifications | Telegram Bot API | Every new request arrives as a Telegram message |

On static hosting (Vercel) there is no back end, so the form opens WhatsApp with the request already filled in.

## Structure

```
.
├── index.html            the site (front end)
├── server.js             small local server to preview the site without the back end
├── docs/                 screenshots for this README
└── backend/              Django back end
    ├── manage.py
    ├── requirements.txt
    ├── .env.example      example settings (no secrets)
    ├── config/           settings and URLs
    └── leads/            the "requests" app
        ├── models.py     requests table
        ├── views.py      receives the form (POST /api/zayavka/)
        ├── admin.py      requests in the admin
        └── telegram.py   sends a request to Telegram
```

## Run it locally

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate          # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
copy .env.example .env          # then fill in your values in .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 8000
```

Site: http://localhost:8000 · Admin with requests: http://localhost:8000/admin/

### Connect Telegram

1. Create a bot with @BotFather and put its token into `.env` (`TELEGRAM_BOT_TOKEN`).
2. Send `/start` to the bot.
3. Run `python manage.py tg_chat_id` — it writes `TELEGRAM_CHAT_ID` into `.env` for you.

## Security

`.env` (bot token, Django secret key, admin password) and the `db.sqlite3` database with requests
are **never committed** — they are listed in `.gitignore`.

---

Contact: [WhatsApp +996 508 081 889](https://wa.me/996508081889)
