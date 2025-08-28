from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import Chemical
from app import schemas, database
from app.services import chemicals as chemical_service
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

# Create a new chemical (ORM)
@router.post("/chemicals/", response_model=schemas.Chemical)
async def create_chemical(chemical: schemas.ChemicalCreate, db: AsyncSession = Depends(get_db)):
    return await chemical_service.create_chemical(db, chemical.dict())

# Read all chemicals (ORM)
@router.get("/chemicals/", response_model=list[schemas.Chemical])
async def read_chemicals(db: AsyncSession = Depends(get_db)):
    return await chemical_service.get_all_chemicals(db)

# Read chemical by id (asyncpg)
@router.get("/chemicals/{id}", response_model=schemas.Chemical)
async def read_chemical_by_id(id: int):
    conn = await asyncpg.connect(get_asyncpg_url())
    row = await conn.fetchrow("SELECT * FROM chemicals WHERE id = $1", id)
    await conn.close()
    if not row:
        raise HTTPException(status_code=404, detail="Chemical not found")
    return dict(row)

# Update a chemical (ORM)
@router.put("/chemicals/{id}", response_model=schemas.Chemical)
async def update_chemical(id: int, chemical: schemas.ChemicalUpdate, db: AsyncSession = Depends(get_db)):
    db_chemical = await chemical_service.get_chemical_by_id(db, id)
    if not db_chemical:
        raise HTTPException(status_code=404, detail="Chemical not found")
    return await chemical_service.update_chemical(db, db_chemical, chemical.dict())

# Delete a chemical (ORM)
@router.delete("/chemicals/{id}")
async def delete_chemical(id: int, db: AsyncSession = Depends(get_db)):
    db_chemical = await chemical_service.get_chemical_by_id(db, id)
    if not db_chemical:
        raise HTTPException(status_code=404, detail="Chemical not found")
    return await chemical_service.delete_chemical(db, db_chemical)
