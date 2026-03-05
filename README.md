# Telegram Mini App

Telegram Mini App с авторизацией через Telegram API: создание и поиск сеансов настольных игр, бронирование столов для двух игроков.

## Структура проекта

- **frontend/** — React, TypeScript, NPM, Vite, Telegram Web App SDK
- **backend/** — Python, Poetry, FastAPI, PostgreSQL

**Poetry:** если команда `poetry` не найдена, установите: `python3 -m pip install --user poetry`. Затем добавьте в PATH каталог, куда pip ставит скрипты (например `~/Library/Python/3.14/bin`), или вызывайте Poetry так: `python3 -m poetry install`, `python3 -m poetry run uvicorn ...`.

## Запуск

### Фронтенд

```bash
cd frontend
npm install
cp .env.example .env   # при необходимости задать VITE_API_URL
npm run dev
```

Приложение будет доступно по адресу [http://localhost:5173](http://localhost:5173).

### Бэкенд вместе с базой данных (Docker)

1. **Запустите PostgreSQL в Docker** (из корня проекта):
  ```bash
   docker compose up -d postgres
  ```
   База будет доступна на `localhost:5432` (логин/пароль/БД: `miniapp`/`miniapp`/`miniapp`).
2. **Запустите бэкенд**:
  ```bash
   cd backend
   poetry install
   cp .env.example .env   # при необходимости задать TELEGRAM_BOT_TOKEN
   poetry run uvicorn app.main:app --reload
  ```
   В `.env` уже указан `DATABASE_URL` под контейнер; менять его не нужно, если БД поднята через `docker compose`.
3. **Проверка:** откройте [http://localhost:8000/health](http://localhost:8000/health) и [http://localhost:8000/docs](http://localhost:8000/docs).

Остановить базу: `docker compose down` (из корня проекта). Данные сохраняются в volume `postgres_data`.

### Переменные окружения

**frontend/.env**


| Переменная   | Описание                                                              |
| ------------ | --------------------------------------------------------------------- |
| VITE_API_URL | URL бэкенда (например [http://localhost:8000](http://localhost:8000)) |


**backend/.env**


| Переменная         | Описание                                                                                          |
| ------------------ | ------------------------------------------------------------------------------------------------- |
| DATABASE_URL       | PostgreSQL (по умолчанию для docker-compose: postgresql://miniapp:miniapp@localhost:5432/miniapp) |
| TELEGRAM_BOT_TOKEN | Токен бота от @BotFather                                                                          |


## Авторизация

Фронт передаёт строку `Telegram.WebApp.initData` в заголовке `X-Telegram-Init-Data`. Бэкенд проверяет подпись и разрешает доступ к защищённым эндпоинтам.

Доменную логику (сеансы, столы, бронирования) можно описать и реализовать на следующих этапах.