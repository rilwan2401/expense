from sqlalchemy import create_engine
from sqlachemy.ext.declarative import declarative_base
from sqllchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///.expenses.db"

engine = create_enine(DATABASE_URL.

connect_args={"check_same_thread":False}

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=enine
)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yeild db
    finally:
        db.close()