from fastapi import APIRouter, HTTPException, Query
from sqlmodel import Session, select

from ...database import engine
from ...models import ObjetActivite

router = APIRouter()


@router.get("/objets_activites", response_model=list[ObjetActivite])
def get_objets_activites(
    offset: int = 0,
    limit: int = Query(default=100, le=100, ge=1),  # validation
):
    query = select(ObjetActivite)
    with Session(engine) as session:
        return session.exec(query.offset(offset).limit(limit)).all()


@router.get("/objets_activites/{objet_activite_id}", response_model=ObjetActivite)
def get_objet_activite(objet_activite_id: int):
    with Session(engine) as session:
        objet_activite = session.get(ObjetActivite, objet_activite_id)
        if not objet_activite:
            raise HTTPException(status_code=404, detail="ObjetActivite not found")
        return objet_activite
