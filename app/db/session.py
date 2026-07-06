from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import settings

DATABASE_URL = "sqlite:///./supplychain.db"

# Create the SQLAlchemy Engine
engine = create_engine(
    settings.database_url,
    echo=True
)

# Create a Session Factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)