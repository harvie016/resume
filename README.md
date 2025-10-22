# Interactive Resume Website

Современное интерактивное веб-резюме, разработанное с использованием FastAPI и современных веб-технологий.

## Особенности

- 🚀 Динамическая загрузка данных через REST API
- 💬 Интеграция с Telegram для обработки сообщений
- 🌓 Адаптивный дизайн и темная тема
- ✨ Интерактивные элементы и анимации
- 📱 Адаптивный дизайн для всех устройств

## Технологии

- Python 3.12+
- FastAPI
- Jinja2
- aiogram
- HTML5/CSS3
- JavaScript

## Установка и запуск

1. Клонируйте репозиторий:
```bash
git clone https://github.com/myzukia/resume.git
cd resume
```

2. Создайте виртуальное окружение и активируйте его:
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/macOS
source .venv/bin/activate
```

3. Установите зависимости:
```bash
pip install -r requirements.txt
```

4. Создайте файл .env и добавьте необходимые переменные окружения:
```
BOT_TOKEN=your_telegram_bot_token
CHAT_ID=your_telegram_chat_id
```

5. Запустите сервер:
```bash
python run.py
```

Сайт будет доступен по адресу: http://localhost:8000

## Структура проекта

```
resume/
├── app/
│   ├── static/
│   │   ├── css/
│   │   └── js/
│   ├── templates/
│   └── main.py
├── run.py
├── requirements.txt
└── README.md
```

## Лицензия

MIT License