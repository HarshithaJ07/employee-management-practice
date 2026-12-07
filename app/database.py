import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

#Read the .env file
load_dotenv()

#take the database address from .env file
DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("URL is not set in .env")

#engine- build connection to a database
engine = create_engine(DATABASE_URL, echo= True)

#that creates session
SessionLocal = sessionmaker(bind=engine, autocommit = False, autoflush = False)

#parent class for all tables
class Base(DeclarativeBase):
    pass

#open session for each request and close it later after the task is done
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()