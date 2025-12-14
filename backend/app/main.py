# app/main.py
from dotenv import load_dotenv
load_dotenv()
from app.routers import chat
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

# --- 2. CONFIGURACIÓN DE PERMISOS (CORS) ---
# Definimos quién tiene permiso para hablar con este backend
origins = [
    "http://localhost:5173",      # Tu frontend (localhost)
    "http://127.0.0.1:5173",      # Tu frontend (IP explícita)
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,        # Lista de orígenes permitidos
    allow_credentials=True,
    # Permitir todos los métodos (GET, POST, etc.)
    allow_methods=["*"],
    allow_headers=["*"],          # Permitir todos los headers
)
# -------------------------------------------


app.include_router(chat.router)
