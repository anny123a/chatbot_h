from fastapi import FastAPI

from database import engine, Base
from auth import router as auth_router
from chat_history import router as chat_router


Base.metadata.create_all(bind=engine)

app = FastAPI(title="LLM Chatbot API")
app.include_router(auth_router)
app.include_router(chat_router)
