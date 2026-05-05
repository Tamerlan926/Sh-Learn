from fastapi import FastAPI
from starlette.middleware.sessions import SessionMiddleware
from app.database import engine, Base
from app import routers_auth, routers_post  # ← Исправлено!
import os

# Создаём таблицы при запуске
Base.metadata.create_all(engine)  # ← Убрали bind=

app = FastAPI(title="FastAPI Blog")

# Middleware для cookie-сессий
app.add_middleware(
    SessionMiddleware,
    secret_key=os.getenv("SECRET_KEY", "dev-secret-key-change-me")
)

# Подключаем роутеры
app.include_router(routers_post.router)      # ← Исправлено!
app.include_router(routers_auth.router)      # ← Исправлено!