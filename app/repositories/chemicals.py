from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.chemical import Chemical

async def get_chemical_by_id(db: AsyncSession, id: int):
    result = await db.execute(select(Chemical).where(Chemical.id == id))
    return result.scalar_one_or_none()

async def get_all_chemicals(db: AsyncSession):
    result = await db.execute(select(Chemical))
    return result.scalars().all()

async def create_chemical(db: AsyncSession, chemical_data: dict):
    db_chemical = Chemical(**chemical_data)
    db.add(db_chemical)
    await db.commit()
    await db.refresh(db_chemical)
    return db_chemical

async def update_chemical(db: AsyncSession, db_chemical, update_data: dict):
    for key, value in update_data.items():
        setattr(db_chemical, key, value)
    await db.commit()
    await db.refresh(db_chemical)
    return db_chemical

async def delete_chemical(db: AsyncSession, db_chemical):
    await db.delete(db_chemical)
    await db.commit()
    return {"ok": True}
