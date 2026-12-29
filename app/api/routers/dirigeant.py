from fastapi import APIRouter, HTTPException, Query
from sqlmodel import Session, select

from ...database import engine
from ...models import Dirigeant

router = APIRouter()


@router.get("/dirigeants", response_model=list[Dirigeant])
def get_dirigeants(
    offset: int = 0,
    limit: int = Query(default=100, le=100, ge=1),  # validation
):
    query = select(Dirigeant)
    with Session(engine) as session:
        return session.exec(query.offset(offset).limit(limit)).all()


@router.get("/dirigeants/{dirigeant_id}", response_model=Dirigeant)
def get_dirigeant(dirigeant_id: int):
    with Session(engine) as session:
        dirigeant = session.get(Dirigeant, dirigeant_id)
        if not dirigeant:
            raise HTTPException(status_code=404, detail="Dirigeant not found")
        return dirigeant
