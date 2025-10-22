from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from typing import List, Dict
from datetime import datetime
import json
import os
from pydantic import BaseModel
from aiogram import Bot
import asyncio
from dotenv import load_dotenv

# Загружаем переменные окружения
load_dotenv()

app = FastAPI(title="Interactive Resume")

# Монтируем статические файлы
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Настраиваем шаблоны
templates = Jinja2Templates(directory="app/templates")

# Модели данных
class ProjectModel(BaseModel):
    title: str
    description: str
    tech_stack: List[str]
    github_link: str = None
    live_demo: str = None

class Experience(BaseModel):
    position: str
    company: str
    period: str
    description: str
    achievements: List[str]

# Данные резюме (обновлено пользователем)
RESUME_DATA = {
    "last_updated": "22 октября 2025 в 09:25",
    "name": "Шпренгель Филипп Юрьевич",
    "personal": {
        "gender": "Мужчина",
        "age": 21,
        "born": "22 сентября 2004",
        "location": "Самара",
        "citizenship": "Россия",
        "work_permit": "Россия",
        "relocate": True,
        "business_trips": False
    },
    "contact": {
        "phone_preferred": "+7 (999) 1056366",
        "phone_plain": "89991056366",
        "email": "mr.svobodin@gmail.com",
        "telegram": "@thelost_world_is_waiting_for_you",
        "github": "https://github.com/harvie016/"
    },
    "title": "Python-разработчик",
    "desired": {
        "specializations": ["Программист", "Разработчик"],
        "employment": "полная занятость",
        "schedule": ["полный день", "удаленная работа"],
        "commute": "не имеет значения"
    },
    "summary": "Я junior Python-разработчик с опытом работы в продуктовой компании. Реализовал внутренние сервисы для автоматизации бизнес-процессов, активно использую FastAPI, SQLAlchemy, PostgreSQL, Docker, Git, REST API, Celery и Redis. Покрываю код тестами (pytest), пишу документацию, участвую в code review и командном развитии.",
    "experience_total": "2 года 2 месяца",
    "experience": [
        {
            "company": "ООО \"ТехноСофт\"",
            "location": "Удалённо",
            "website": "https://www.technosoft.ru/",
            "industry": "Информационные технологии, системная интеграция, интернет",
            "department": "Разработка программного обеспечения",
            "period": "Сентябрь 2024 — Август 2025",
            "duration": "1 год",
            "position": "Junior Python-разработчик",
            "responsibilities": [
                "Участвовал в разработке внутренней системы мониторинга серверов: писал модули для сбора и анализа метрик (нагрузка CPU, RAM, диска), реализовал экспорт данных в CSV и интеграцию с Telegram для алертов.",
                "Разрабатывал новые фичи и улучшал существующие сервисы для автоматизации документооборота с помощью FastAPI и PostgreSQL.",
                "Внедрял API-интеграции с внешними сервисами: подключение к платёжным шлюзам, сервисам проверки данных, электронной подписи.",
                "Оптимизировал существующие сервисы — переписал методы на асинхронные, добавил кеширование результатов в Redis.",
                "Проводил рефакторинг и покрытие тестами ключевых участков кода, участвовал в командных code review."
            ],
            "achievements": [
                "За 8 месяцев реализовал и вывел в продакшн 7 новых фичей по автоматизации документооборота, ускорив обработку документов на 30%.",
                "Снизил нагрузку на мастер-базу данных и увеличил скорость API с 750 мс до 220 мс.",
                "Запустил систему автоматических алертов — время реагирования сократилось примерно на 40%.",
                "Оформил документацию и гайд по интеграции API для других команд."
            ]
        },
        {
            "company": "Самарский государственный экономический университет",
            "position": "Системный администратор",
            "period": "Июнь 2023 — Июль 2024",
            "duration": "1 год 2 месяца",
            "responsibilities": [
                "Настройка и поддержка серверов, сетевой инфраструктуры и ПО.",
                "Обеспечение информационной безопасности и резервного копирования.",
                "Управление доступом пользователей и мониторинг систем.",
                "Автоматизировал процессы и разработал инструменты администрирования, повысив эффективность на 30%."
            ]
        }
    ],
    "education": [
        {
            "institution": "Самарский государственный экономический университет",
            "faculty": "Институт экономики и управления на предприятии",
            "specialty": "Прикладная информатика",
            "status": "Неоконченное высшее",
            "graduation": "2026"
        }
    ],
    "courses": [
        {"name": "VTB junior", "year": 2025, "institution": "ВТБ"}
    ],
    "skills": [
        "Python", "FastAPI", "SQLAlchemy", "PostgreSQL", "Redis", "Docker",
        "Celery", "asyncio", "REST API", "Git", "GitHub Actions", "Linux",
        "pytest", "CI/CD", "n8n", "pandas", "HTML", "CSS", "Go", "ООП"
    ],
    "achievements_summary": [
        "Ускорил обработку документов на 30%",
        "Увеличил скорость API в 3-4 раза в ряде задач",
        "Сократил рутину для бизнеса минимум на 30%"
    ],
    "certificates": [
        {"name": "VTB junior (Python разработчик)", "issuer": "ВТБ", "date": "2025"}
    ],
    "social": {
        "github": "https://github.com/harvie016/",
        "telegram": "@thelost_world_is_waiting_for_you"
    },
    "projects": [
        {
            "title": "Interactive Resume Website",
            "description": "Современный интерактивный сайт-резюме, разработанный с использованием FastAPI и современных веб-технологий. Сайт включает в себя динамическую загрузку данных через API, интерактивные элементы, темную тему, систему обратной связи через Telegram-бота и адаптивный дизайн.",
            "tech_stack": ["Python", "FastAPI", "JavaScript", "HTML", "CSS", "aiogram", "Jinja2"],
            "features": [
                "Динамическая загрузка данных через REST API",
                "Интеграция с Telegram для обработки сообщений",
                "Адаптивный дизайн и темная тема",
                "Интерактивные элементы и анимации",
                "Структурированное представление опыта и навыков"
            ],
            "github_link": "https://github.com/harvie016/resume",
            
        },
        {
            "title": "MoniHelper",
            "description": "Инструмент для системного мониторинга, разработанный на Python. Позволяет отслеживать основные метрики компьютера — загрузку процессора, использование оперативной памяти, температуру компонентов и состояние оборудования. Проект включает пользовательский интерфейс и интеграцию с Telegram-ботом для удалённого получения отчётов о производительности.",
            "tech_stack": ["Python", "psutil", "tkinter", "aiogram", "SQLite", "logging"],
            "features": [
                "Мониторинг системных метрик в реальном времени",
                "Графический интерфейс на tkinter",
                "Интеграция с Telegram для удаленного мониторинга",
                "Логирование данных в SQLite",
                "Настраиваемые пороговые значения для алертов"
            ],
            "github_link": "https://github.com/harvie016/MoniHelper_rust"
        },
        {
            "title": "Translation OCR Tool",
            "description": "Программа для распознавания и перевода текста с изображений. Реализована с помощью OCR-модуля Tesseract для извлечения текста с пользовательских скриншотов и API-переводчика для перевода между английским и русским языками.",
            "tech_stack": ["Python", "Tesseract OCR", "Google Translate API", "Pillow", "PyQt"],
            "features": [
                "Распознавание текста с изображений",
                "Автоматический перевод ENG-RUS",
                "Пользовательский интерфейс на PyQt",
                "Поддержка различных форматов изображений",
                "Сохранение истории переводов"
            ],
            "github_link": "https://github.com/harvie016/translation-of-the-text-in-the-screenshot-ENG-RUS"
        },
        {
            "title": "Windows Account Manager",
            "description": "Сценарий для автоматической смены паролей локальных пользователей Windows. Использует встроенные функции управления учётными записями через PowerShell. Проект применяется для упрощения администрирования и усиления безопасности при управлении несколькими системами.",
            "tech_stack": ["Python", "PowerShell", "Windows API", "cryptography"],
            "features": [
                "Автоматическая смена паролей",
                "Управление локальными учетными записями",
                "Журналирование изменений",
                "Безопасное хранение учетных данных",
                "Поддержка групповых политик"
            ],
            "github_link": "https://github.com/harvie016/changing-the-password-on-computer-accounts"
        }
    ]
}

# Маршруты
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {
        "request": request,
        **RESUME_DATA
    })

@app.get("/api/skills")
async def get_skills():
    return JSONResponse(content=RESUME_DATA.get("skills", {}))

@app.get("/api/projects")
async def get_projects():
    return JSONResponse(content=RESUME_DATA.get("projects", []))

@app.post("/api/contact")
async def contact(
    name: str = Form(...),
    email: str = Form(...),
    message: str = Form(...)
):
    try:
        bot_token = os.getenv("BOT_TOKEN")
        chat_id = os.getenv("CHAT_ID")
        
        if not bot_token or not chat_id:
            raise HTTPException(status_code=500, detail="Ошибка конфигурации бота")
        
        bot = Bot(token=bot_token)
        
        # Формируем сообщение
        text = f"📨 Новое сообщение с сайта-резюме!\n\n" \
               f"👤 От: {name}\n" \
               f"📧 Email: {email}\n\n" \
               f"💬 Сообщение:\n{message}"
        
        # Отправляем сообщение
        await bot.send_message(chat_id=chat_id, text=text, parse_mode="HTML")
        await bot.session.close()  # Закрываем сессию бота
        
        return {"status": "success", "message": "Сообщение отправлено"}
    except Exception as e:
        return {"status": "error", "message": str(e)}

@app.get("/api/stats")
async def get_stats():
    projects = RESUME_DATA.get("projects", [])
    skills = RESUME_DATA.get("skills", [])
    # skills can be dict (categories) or list
    if isinstance(skills, dict):
        skills_count = sum(len(v) for v in skills.values())
    else:
        skills_count = len(skills)

    return {
        "projects_completed": len(projects),
        "years_experience": RESUME_DATA.get("experience_total", None) or len(RESUME_DATA.get("experience", [])),
        "skills_count": skills_count,
        "certificates": len(RESUME_DATA.get("certificates", []))
    }

# Эндпоинт для интерактивной временной шкалы
@app.get("/api/timeline")
async def get_timeline():
    timeline_data = []
    
    # Добавляем опыт работы
    for exp in RESUME_DATA.get("experience", []):
        date = exp.get("period") or exp.get("duration") or ""
        title = exp.get("position") or exp.get("company") or "Опыт"
        subtitle = exp.get("company") or exp.get("institution") or ""
        # content: prefer description, else responsibilities or achievements
        if exp.get("description"):
            content = exp.get("description")
        else:
            parts = []
            if exp.get("responsibilities"):
                parts.append("; ".join(exp.get("responsibilities")))
            if exp.get("achievements"):
                parts.append("; ".join(exp.get("achievements")))
            content = "\n".join(parts) if parts else None
        timeline_data.append({
            "date": date,
            "type": "experience",
            "title": title,
            "subtitle": subtitle,
            "content": content
        })
    
    # Добавляем сертификаты
    for cert in RESUME_DATA.get("certificates", []):
        timeline_data.append({
            "date": cert.get("date"),
            "type": "certificate",
            "title": cert.get("name"),
            "subtitle": cert.get("issuer"),
            "content": None
        })
    
    return sorted(timeline_data, key=lambda x: x["date"], reverse=True)