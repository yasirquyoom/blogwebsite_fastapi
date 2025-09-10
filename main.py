import os
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware

from app.database.database import engine, get_db
from app.models import models
from app.routes import auth, posts, admin

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Blog API",
    description="A simple API for a blog application with user and admin endpoints",
    version="0.1.0",
    docs_url="/docs" if os.getenv("ENVIRONMENT", "development") != "production" else None,
    redoc_url="/redoc" if os.getenv("ENVIRONMENT", "development") != "production" else None
)

# Configure CORS
allowed_origins = os.getenv("ALLOWED_ORIGINS", "*").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(posts.router)
app.include_router(admin.router)


@app.get("/")
async def read_root():
    return {
        "message": "Welcome to the Blog API",
        "docs": "/docs",
        "endpoints": {
            "authentication": "/token",
            "users": "/users",
            "posts": "/posts",
            "admin": "/admin"
        }
    }


@app.get("/health")
async def health_check(db = Depends(get_db)):
    return {"status": "healthy"}


# Removed development server code for production deployment