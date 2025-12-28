from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from database.database import engine, Base
import os
import web_ssr.pages_router
from api.api_router import api_router

app = FastAPI(title="Social network 'Friendline'")

# CORS configuration for Vue.js SPA
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vite dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

os.makedirs("static/uploads", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(web_ssr.pages_router.router)
app.include_router(api_router)

