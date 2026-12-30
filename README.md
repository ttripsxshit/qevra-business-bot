# QEVRA Business Bot

Telegram bot template for business communication and project requests, built with **Python** and **Aiogram 3**.

---

## Features

- Service information and navigation
- Service cost calculator
- Project request form with FSM
- FAQ responses
- Text-based quick answers
- Modular handlers and keyboards

---

## Tech Stack

- Python 3
- Aiogram 3
- FSM
- python-dotenv

---

## Project Structure

```text
.
├── config/
│   └── config.py
├── data/
│   └── requests.json
├── handlers/
├── keyboards/
├── states/
├── utils/
├── .env.example
├── .gitignore
├── main.py
└── requirements.txt
```

---

## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and set your values:

```env
BOT_TOKEN=your_bot_token
ADMIN_ID=your_telegram_id
```

Start the bot from the project root:

```bash
python main.py
```

---

Developed by **QEVRA**.
