# define video game model, the blueprint

# imports
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

# base class for database models
Base = declarative_base()

# the video gane table
class VideoGame(Base):
    __tablename__   = "games"

    id              = Column("ID", Integer, primary_key=True)
    title           = Column("Title", String)
    year            = Column("Year", Integer)
    player_mode     = Column("Player Mode", String)
    genre           = Column("Genre", String)