from pydantic import BaseModel

class GameRequest(BaseModel):
    game_name: str
    developer: str
    genre: str
    price: float
    release_year: int