# Telegram Mini App

Telegram Mini App с авторизацией через Telegram API: создание и поиск сеансов настольных игр, бронирование столов для двух игроков.

## Структура проекта

- **frontend/** — React, TypeScript, NPM, Vite, Telegram Web App SDK
- **backend/** — Python, Poetry, FastAPI, PostgreSQL

## Запуск

### Фронтенд

```bash
cd frontend
npm install
cp .env.example .env   # при необходимости задать VITE_API_URL
npm run dev
```

Приложение будет доступно по адресу http://localhost:5173.

### Бэкенд

Требуется запущенный PostgreSQL.

```bash
cd backend
poetry install
cp .env.example .env   # задать DATABASE_URL и TELEGRAM_BOT_TOKEN
poetry run uvicorn app.main:app --reload
```

API будет доступен по адресу http://localhost:8000. Документация: http://localhost:8000/docs.

### Переменные окружения

**frontend/.env**

| Переменная     | Описание                    |
|----------------|-----------------------------|
| VITE_API_URL   | URL бэкенда (например http://localhost:8000) |

**backend/.env**

| Переменная         | Описание                          |
|--------------------|-----------------------------------|
| DATABASE_URL       | PostgreSQL (postgresql://user:pass@host:5432/dbname) |
| TELEGRAM_BOT_TOKEN | Токен бота от @BotFather           |

## Авторизация

Фронт передаёт строку `Telegram.WebApp.initData` в заголовке `X-Telegram-Init-Data`. Бэкенд проверяет подпись и разрешает доступ к защищённым эндпоинтам.

Доменную логику (сеансы, столы, бронирования) можно описать и реализовать на следующих этапах.
