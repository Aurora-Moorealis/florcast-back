from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from routers import ROUTERS

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
    description="API of floration events"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    """Root endpoint"""
    
    return {
        "message": "Welcome to florcast-back API - API of flowers",
        "version": settings.APP_VERSION,
        "docs": "/docs",
        "description": app.description
    }

for router in ROUTERS:
    app.include_router(router)