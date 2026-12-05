import os
from dotenv import load_dotenv
from sqlmodel import Session, SQLModel, create_engine

load_dotenv()

database_url=os.getenv("database_url")
if not database_url:
    raise RuntimeError("database_url is missing in your .env file..")

engine = create_engine(database_url,echo=True)

def create_db_and_tables() -> None:
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

