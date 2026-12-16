from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from config import get_settings

settings = get_settings()

engine = create_engine(settings.database_url, echo=False, pool_pre_ping=True, hide_parameters=True)

SessionFactory = sessionmaker(engine, expire_on_commit=True)


def get_db():
    with SessionFactory() as session:
        yield session
