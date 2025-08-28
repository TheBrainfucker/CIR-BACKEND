from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import InventoryLog
from app import schemas, database
from app.services import logs as logs_service
import asyncpg
import os

router = APIRouter()

async def get_db():
    async with database.AsyncSessionLocal() as session:
        yield session

def get_asyncpg_url():
    """Get the correct database URL for asyncpg based on environment"""
    env = os.getenv("ENVIRONMENT", "local").lower()
    if env == "docker":
        url = os.getenv("DATABASE_URL_DOCKER")
    elif env == "azure":
        url = os.getenv("DATABASE_URL_AZURE")
    else:
        url = os.getenv("DATABASE_URL_LOCAL")
    
    # Remove the +asyncpg part for pure asyncpg connection
    return url.replace("postgresql+asyncpg://", "postgresql://")

# Create a log entry (ORM)
@router.post("/chemicals/{id}/log", response_model=schemas.InventoryLog)
async def create_log(id: int, log: schemas.InventoryLogCreate, db: AsyncSession = Depends(get_db)):
    from app.models.chemical import Chemical
    from sqlalchemy.future import select
    result = await db.execute(select(Chemical).where(Chemical.id == id))
    chemical = result.scalar_one_or_none()
    if not chemical:
        raise HTTPException(status_code=404, detail="Chemical not found")
    return await logs_service.create_log(db, id, log.dict())

# Read all logs for a chemical (asyncpg)
@router.get("/chemicals/{id}/logs", response_model=list[schemas.InventoryLog])
async def read_logs(id: int):
    conn = await asyncpg.connect(get_asyncpg_url())
    rows = await conn.fetch("SELECT * FROM inventory_logs WHERE chemical_id = $1 ORDER BY timestamp DESC", id)
    await conn.close()
    return [dict(row) for row in rows]
