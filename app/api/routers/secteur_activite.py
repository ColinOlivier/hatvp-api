from fastapi import APIRouter, HTTPException, Query
from sqlmodel import Session, select

from ...database import engine
from ...models import SecteurActivite

router = APIRouter()


@router.get("/secteurs_activites", response_model=list[SecteurActivite])
def get_secteurs_activites(
    offset: int = 0,
    limit: int = Query(default=100, le=100, ge=1),  # validation
):
    query = select(SecteurActivite)
    with Session(engine) as session:
        return session.exec(query.offset(offset).limit(limit)).all()


@router.get("/secteurs_activites/{secteur_activite_id}", response_model=SecteurActivite)
def get_secteur_activite(secteur_activite_id: int):
    with Session(engine) as session:
        secteur_activite = session.get(SecteurActivite, secteur_activite_id)
        if not secteur_activite:
            raise HTTPException(status_code=404, detail="SecteurActivite not found")
        return secteur_activite
