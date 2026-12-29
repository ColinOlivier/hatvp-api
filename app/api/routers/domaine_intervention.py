from fastapi import APIRouter, HTTPException, Query
from sqlmodel import Session, select

from ...database import engine
from ...models import DomaineIntervention

router = APIRouter()


@router.get("/domaines_interventions", response_model=list[DomaineIntervention])
def get_domaine_interventions(
    offset: int = 0,
    limit: int = Query(default=100, le=100, ge=1),  # validation
):
    query = select(DomaineIntervention)
    with Session(engine) as session:
        return session.exec(query.offset(offset).limit(limit)).all()


@router.get(
    "/domaines_interventions/{domaine_intervention_id}",
    response_model=DomaineIntervention,
)
def get_domaine_intervention(domaine_intervention_id: int):
    with Session(engine) as session:
        domaine_intervention = session.get(DomaineIntervention, domaine_intervention_id)
        if not domaine_intervention:
            raise HTTPException(status_code=404, detail="DomaineIntervention not found")
        return domaine_intervention
