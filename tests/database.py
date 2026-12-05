from app.config import settings
from sqlalchemy import create_engine, URL
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = URL.create(
    "postgresql",
    username=settings.testing_database_username,
    password=settings.testing_database_password,
    host=settings.testing_database_hostname,
    port=settings.testing_database_port,
    database=settings.testing_database_name,
)
engine = create_engine(SQLALCHEMY_DATABASE_URL)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)



