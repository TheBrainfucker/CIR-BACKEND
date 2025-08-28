from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories import chemicals as repo
from app.models import Chemical

async def get_chemical_by_id(db: AsyncSession, id: int):
    return await repo.get_chemical_by_id(db, id)

async def get_all_chemicals(db: AsyncSession):
    return await repo.get_all_chemicals(db)

async def create_chemical(db: AsyncSession, chemical_data: dict):
    return await repo.create_chemical(db, chemical_data)

async def update_chemical(db: AsyncSession, db_chemical, update_data: dict):
    return await repo.update_chemical(db, db_chemical, update_data)

async def delete_chemical(db: AsyncSession, db_chemical):
    return await repo.delete_chemical(db, db_chemical)
