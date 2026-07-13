from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "mysql+pymysql://root:123456@localhost:3306/game_store_db" 

engine = create_engine(DATABASE_URL, echo = False)

Base = declarative_base()
SessionLocal = sessionmaker(
    autoflush = False,
    autocommit = False,
    bind = engine
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()