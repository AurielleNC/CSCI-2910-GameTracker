# connect to SQLite, gametracker.db

# imports
from sqlalchemy import create_engine          # allows to connect to database
from sqlalchemy.orm import sessionmaker       # allows to talk to database (when using CRUD, use a session)
from models import Base

# database file location
DATABASE_URL = "sqlite:///gametracker.db"

engine = create_engine(DATABASE_URL)         # establish a connection 

SessionLocal = sessionmaker(bind=engine)     # create sessions for database operations

# create all database tables
def create_tables():
    Base.metadata.create_all(bind=engine)