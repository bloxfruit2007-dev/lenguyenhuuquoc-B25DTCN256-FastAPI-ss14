from fastapi import FastAPI, HTTPException, status, Depends
from database import Base, engine, get_db
import service
from schema import GameRequest
from sqlalchemy.orm import Session
Base.metadata.create_all(bind=engine)
app = FastAPI()

# API 1: Kiểm tra server
@app.get("/health")
def health():
    return {"status": "api is running"}

# API 2: Lấy danh sách game
@app.get("/games")
def get_all_list(db: Session = Depends(get_db)):
    list_game = service.get_all_games(db)
    return list_game

# API 3: Lấy chi tiết game theo ID
@app.get("/games/{game_id}")
def get_game_by_id(game_id: int, db: Session = Depends(get_db)):
    game = service.get_game_by_id(game_id, db)
    if not game:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Khong tim thay game"
        )
    return game # Đã sửa: bổ sung return dữ liệu

# API 4: Thêm game mới
@app.post("/games")
def add_game(new_game: GameRequest, db: Session = Depends(get_db)):
    return service.post_game(new_game, db)

# API 5: Cập nhật game
@app.put("/games/{game_id}")
def put_game_id(game_id: int, update_data: GameRequest, db: Session = Depends(get_db)):
    game = service.update_game(game_id, update_data, db)
    if not game:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Khong tim thay game de cap nhat"
        )
    return game

# API 6: Xóa game
@app.delete("/games/{game_id}")
def delete_game_id(game_id: int, db: Session = Depends(get_db)):
    deleted = service.delete_game(game_id, db)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Khong tim thay game de xoa"
        )
    return {"message": "da xoa"}