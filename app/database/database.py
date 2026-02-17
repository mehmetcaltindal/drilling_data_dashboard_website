from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

import os
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from app.database.config import Settings


settings = Settings()
SQLALCHEMY_DATABASE_URL = f'postgresql://{settings.db_user}:{settings.db_password}@{settings.db_host}/{settings.database}'
engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()   # We will build tables on top of this base model. 


# The above is copy-paste for all projects. Tables will be defined under models.py. We dont need to use any GUI for db like PGAdmin.

def get_db():           # ORM --> Everytime there is a request, we will open a session and then close it
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()