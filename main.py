from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src import settings
from routers import ROUTERS
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="FLORCAST",
    version="0.1.0",
    debug=settings.is_local(),
    description="API of floration events"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    """Root endpoint"""
    
    return {
        "message": "Welcome to florcast-back API - API of flowers",
        "version": "0.1.0",
        "docs": "/docs",
        "description": app.description
    }

for router in ROUTERS:
    app.include_router(router)