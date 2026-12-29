from fastapi import APIRouter, HTTPException, Query
from sqlmodel import Session, select

from ...database import engine
from ...models import Representant

router = APIRouter()


@router.get("/representants", response_model=list[Representant])
def get_representants(
    offset: int = 0,
    limit: int = Query(default=100, le=100, ge=1),  # validation
):
    query = select(Representant)
    with Session(engine) as session:
        return session.exec(query.offset(offset).limit(limit)).all()


@router.get("/representants/{representant_id}", response_model=Representant)
def get_representant(representant_id: int):
    with Session(engine) as session:
        representant = session.get(Representant, representant_id)
        if not representant:
            raise HTTPException(status_code=404, detail="Representant not found")
        return representant
