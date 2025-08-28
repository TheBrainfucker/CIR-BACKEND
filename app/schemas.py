from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from enum import Enum

class ActionType(str, Enum):
    add = "add"
    remove = "remove"
    update = "update"

class ChemicalBase(BaseModel):
    name: str
    cas_number: str
    quantity: float
    unit: str

class ChemicalCreate(ChemicalBase):
    pass

class ChemicalUpdate(ChemicalBase):
    pass

class Chemical(ChemicalBase):
    id: int
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    class Config:
        orm_mode = True

class InventoryLogBase(BaseModel):
    action_type: ActionType
    quantity: float

class InventoryLogCreate(InventoryLogBase):
    pass

class InventoryLog(InventoryLogBase):
    id: int
    chemical_id: int
    timestamp: datetime

    class Config:
        orm_mode = True
