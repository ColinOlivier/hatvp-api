from fastapi import APIRouter, HTTPException, Query
from sqlmodel import Session, select

from ...database import engine
from ...models import NiveauIntervention

router = APIRouter()


@router.get("/niveaux_interventions", response_model=list[NiveauIntervention])
def get_niveau_interventions(
    offset: int = 0,
    limit: int = Query(default=100, le=100, ge=1),  # validation
):
    query = select(NiveauIntervention)
    with Session(engine) as session:
        return session.exec(query.offset(offset).limit(limit)).all()


@router.get(
    "/niveaux_interventions/{niveau_intervention_id}", response_model=NiveauIntervention
)
def get_niveau_intervention(niveau_intervention_id: int):
    with Session(engine) as session:
        niveau_intervention = session.get(NiveauIntervention, niveau_intervention_id)
        if not niveau_intervention:
            raise HTTPException(status_code=404, detail="NiveauIntervention not found")
        return niveau_intervention
