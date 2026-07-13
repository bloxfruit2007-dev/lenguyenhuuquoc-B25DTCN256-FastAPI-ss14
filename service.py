from sqlalchemy.orm import Session
from sqlalchemy import func
from models import Games
from schema import GameRequest

# API 2: Lấy toàn bộ danh sách game
def get_all_games(db: Session):
    return db.query(Games).all()

# API 3: Lấy chi tiết game theo ID
def get_game_by_id(game_id: int, db: Session):
    return db.query(Games).filter(Games.id == game_id).first()

# API 4: Thêm game mới
def post_game(new_game: GameRequest, db: Session):
    game = Games(
        game_name = new_game.game_name,
        developer = new_game.developer,
        genre = new_game.genre,
        price = new_game.price,
        release_year = new_game.release_year
    )
    db.add(game)
    db.commit()
    db.refresh(game)
    return game

# API 5: Cập nhật game
def update_game(game_id: int, update_data: GameRequest, db: Session):
    find_game = db.query(Games).filter(Games.id == game_id).first()
    if find_game:
        find_game.game_name = update_data.game_name
        find_game.developer = update_data.developer
        find_game.genre = update_data.genre
        find_game.price = update_data.price
        find_game.release_year = update_data.release_year
        db.commit()
        db.refresh(find_game)
        return find_game
    return None

# API 6: Xóa game
def delete_game(game_id: int, db: Session):
    find_game = db.query(Games).filter(Games.id == game_id).first()
    if find_game:
        db.delete(find_game)
        db.commit()
        return True
    return False
