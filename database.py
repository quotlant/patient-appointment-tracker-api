from sqlalchemy import create_engine #creates sqlalchemy engine instance
from sqlalchemy.ext.declarative import declarative_base #creates a base class for our classes definitions. defines structure of database tables
from sqlalchemy.orm import sessionmaker #used to create new database session

DATABASE_URL = "sqlite:///./appointments.db" #this defines the url for database connection.

#engine is the bridge between python and the db. Without an engine, SQLAlchemy has no way to send SQL queries to your database.
engine = create_engine(DATABASE_URL,
                       connect_args={"check_same_thread": False}) #This line creates a connection engine that SQLAlchemy uses to communicate with your database.

Base = declarative_base() #creates a base class that all of your database models will inherit from.

SessionLocal = sessionmaker(
    autoflush=False, 
    autocommit=False, 
    bind=engine) #This line creates a session factory. A session is what your application actually uses to interact with the database (query, insert, update, delete records).

#function that simply tells FastAPI how to create and clean up a database session whenever one is needed.
def get_db():
    db = SessionLocal() #SessionLocal is a session factory.
    try:
        yield db
    finally:
        db.close()