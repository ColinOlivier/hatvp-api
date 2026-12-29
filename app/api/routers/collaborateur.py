from fastapi import APIRouter, HTTPException, Query
from sqlmodel import Session, select

from ...database import engine
from ...models import Collaborateur

router = APIRouter()


@router.get("/collaborateurs", response_model=list[Collaborateur])
def get_collaborateurs(
    offset: int = 0,
    limit: int = Query(default=100, le=100, ge=1),  # validation
):
    query = select(Collaborateur)
    with Session(engine) as session:
        return session.exec(query.offset(offset).limit(limit)).all()


@router.get("/collaborateurs/{collaborateur_id}", response_model=Collaborateur)
def get_collaborateur(collaborateur_id: int):
    with Session(engine) as session:
        collaborateur = session.get(Collaborateur, collaborateur_id)
        if not collaborateur:
            raise HTTPException(status_code=404, detail="Collaborateur not found")
        return collaborateur
