from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.logging import setup_logging

from app.db.base import Base
from app.db.session import engine

logger = setup_logging()

logger.info("Creating database tables...")

Base.metadata.create_all(bind=engine)

logger.info("Database tables created successfully.")

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting SupplyChain AI Copilot...")

    yield

    logger.info("Shutting down SupplyChain AI Copilot...")