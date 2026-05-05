from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os

# read .env file
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# create a connection for data base
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# divided sessions each one request
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# all modules inherit from this class
Base = declarative_base()


# for enter data base -- Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
