import os
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

load_dotenv()

env = os.getenv("ENVIRONMENT", "local").lower()
if env == "docker":
    DATABASE_URL = os.getenv("DATABASE_URL_DOCKER")
elif env == "azure":
    DATABASE_URL = os.getenv("DATABASE_URL_AZURE")
else:
    DATABASE_URL = os.getenv("DATABASE_URL_LOCAL")

engine = create_async_engine(DATABASE_URL, future=True, echo=True)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
