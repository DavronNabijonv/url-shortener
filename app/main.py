from fastapi import FastAPI
from .database import engine, Base
from .routes import url


# create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="URL Shortener",
    description="Service of Create short URL",
    version="1.0.0"
)


# connect routes
app.include_router(url.router)
