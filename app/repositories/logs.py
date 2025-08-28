from sqlalchemy.ext.asyncio import AsyncSession
from app.models.log import InventoryLog, ActionType

async def create_log(db: AsyncSession, chemical_id: int, log_data: dict):
    db_log = InventoryLog(chemical_id=chemical_id, **log_data)
    db.add(db_log)
    await db.commit()
    await db.refresh(db_log)
    return db_log
