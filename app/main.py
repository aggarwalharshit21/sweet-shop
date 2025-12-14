from fastapi import FastAPI
from .database import Base, engine
from .routers import auth, sweets

def create_app():
    app = FastAPI(title="Sweet Shop Management System")

    Base.metadata.create_all(bind=engine)

    app.include_router(auth.router)
    app.include_router(sweets.router)

    return app

app = create_app()
