from sqlalchemy import Column, Integer, String, Float
from database import Base

class Games(Base):
    __tablename__ = 'games'
    id = Column(Integer, primary_key = True, index = True, autoincrement = True)
    game_name = Column(String(100), nullable = False)
    developer = Column(String(100), nullable = False)
    genre = Column(String(50), nullable = False)
    price = Column(Float, default = 0.0)
    release_year = Column(Integer, nullable = False)