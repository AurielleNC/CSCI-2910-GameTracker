# create FastAPI, add routes, starts server

# imports
from fastapi import FastAPI
from database import create_tables
from models import VideoGame
from database import SessionLocal
from pydantic import BaseModel


# data required to create a game
class GameCreate(BaseModel):
    title: str
    year: int
    player_mode: str
    genre: str

app = FastAPI()

# create database tables when the API starts
create_tables()

# home route
@app.get("/")
def home():
    return {"message": "GameTracker API is running"}

# ------------------------------------------------------------------------------------------
# CREATING THE CRRUDS
# ------------------------------------------------------------------------------------------

# get all games
@app.get("/games")
def get_games():
    db = SessionLocal()

    games = db.query(VideoGame).all()

    return games

# ------------------------------------------------------------------------------------------

# add a game
@app.post("/games")
def create_game(game: GameCreate):
    db = SessionLocal()

    new_game = VideoGame(
        title=game.title,
        year=game.year,
        player_mode=game.player_mode,
        genre=game.genre
    )

    db.add(new_game)
    db.commit()

    return {"message": "Game added"}

# ------------------------------------------------------------------------------------------

# get a game by ID
@app.get("/games/{game_id}")
def get_game(game_id: int):
    db = SessionLocal()

    game = db.query(VideoGame).filter(VideoGame.id == game_id).first()

    return game

# ------------------------------------------------------------------------------------------

# update a game
@app.put("/games/{game_id}")
def update_game(game_id: int, game: GameCreate):
    db = SessionLocal()

    existing_game = db.query(VideoGame).filter(VideoGame.id == game_id).first()

    existing_game.title = game.title
    existing_game.year = game.year
    existing_game.player_mode = game.player_mode
    existing_game.genre = game.genre

    db.commit()

    return {"message": "Game updated"}

# ------------------------------------------------------------------------------------------

# delete a game
@app.delete("/games/{game_id}")
def delete_game(game_id: int):
    db = SessionLocal()

    game = db.query(VideoGame).filter(VideoGame.id == game_id).first()

    db.delete(game)
    db.commit()

    return {"message": "Game deleted"}

# ------------------------------------------------------------------------------------------