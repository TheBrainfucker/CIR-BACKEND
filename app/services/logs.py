from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories import logs as repo
from app.models import InventoryLog, ActionType

async def create_log(db: AsyncSession, chemical_id: int, log_data: dict):
    return await repo.create_log(db, chemical_id, log_data)
