from fastapi import APIRouter, HTTPException, Query
from sqlmodel import Session, select

from ...database import engine
from ...models import Exercice

router = APIRouter()


@router.get("/exercices", response_model=list[Exercice])
def get_exercices(
    offset: int = 0,
    limit: int = Query(default=100, le=100, ge=1),  # validation
):
    query = select(Exercice)
    with Session(engine) as session:
        return session.exec(query.offset(offset).limit(limit)).all()


@router.get("/exercices/{exercice_id}", response_model=Exercice)
def get_exercice(exercice_id: int):
    with Session(engine) as session:
        exercice = session.get(Exercice, exercice_id)
        if not exercice:
            raise HTTPException(status_code=404, detail="Exercice not found")
        return exercice
