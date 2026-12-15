
from collections.abc import Generator

from sqlalchemy import URL, create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import settings

database_url = URL.create(drivername="postgresql+psycopg", 
                          username=settings.postgres_user, 
                          password=settings.postgres_password.get_secret_value(), 
                          host="db", 
                          port=5432, 
                          database=settings.postgres_db, )

class Base(DeclarativeBase):
    pass

engine = create_engine(database_url, 
                       pool_pre_ping=True, )


SessionLocal = sessionmaker(bind=engine, 
                            autoflush=False, 
                            autocommit=False, )


# Base class for ORM models
class Base(DeclarativeBase):
    pass


# Database dependency
def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
