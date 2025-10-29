# backend/schemas.py
from pydantic import BaseModel
from typing import Dict, Any
from datetime import datetime

class ScenarioBase(BaseModel):
    name: str
    parameters: Dict[str, Any]

class ScenarioCreate(ScenarioBase):
    pass

class Scenario(ScenarioBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True
