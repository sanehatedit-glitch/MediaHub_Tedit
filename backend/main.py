from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.models.user import User
from app.models.media import Media

# Import routers after creating them
from app.routers import auth, users, dashboard, media

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="MediaHub API",
    description="Media Management Platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(users.router, prefix="/api/users", tags=["Users"])
app.include_router(dashboard.router, prefix="/api", tags=["Dashboard"])
app.include_router(media.router, prefix="/api/media", tags=["Media"])


@app.get("/")
def home():
    return {"message": "Welcome to MediaHub API"}