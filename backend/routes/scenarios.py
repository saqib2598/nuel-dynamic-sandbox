# backend/routes/scenarios.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas
from ..database import get_db

router = APIRouter(prefix="/api/scenarios", tags=["scenarios"])

@router.post("/", response_model=schemas.Scenario)
def create_scenario(scenario: schemas.ScenarioCreate, db: Session = Depends(get_db)):
    db_obj = models.Scenario(name=scenario.name, parameters=scenario.parameters)
    db.add(db_obj)
    try:
        db.commit()
        db.refresh(db_obj)
    except Exception:
        db.rollback()
        raise HTTPException(status_code=400, detail="Scenario name must be unique")
    return db_obj

@router.get("/", response_model=list[schemas.Scenario])
def list_scenarios(db: Session = Depends(get_db)):
    return db.query(models.Scenario).order_by(models.Scenario.created_at.desc()).all()

@router.get("/{scenario_id}", response_model=schemas.Scenario)
def get_scenario(scenario_id: int, db: Session = Depends(get_db)):
    db_obj = db.query(models.Scenario).filter(models.Scenario.id == scenario_id).first()
    if not db_obj:
        raise HTTPException(status_code=404, detail="Scenario not found")
    return db_obj
