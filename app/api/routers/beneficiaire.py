from fastapi import APIRouter, HTTPException, Query
from sqlmodel import Session, select

from ...database import engine
from ...models import Beneficiaire

router = APIRouter()


@router.get("/beneficiaires", response_model=list[Beneficiaire])
def get_beneficiaires(
    offset: int = 0,
    limit: int = Query(default=100, le=100, ge=1),  # validation
):
    query = select(Beneficiaire)
    with Session(engine) as session:
        return session.exec(query.offset(offset).limit(limit)).all()


@router.get("/beneficiaires/{beneficiaire_id}", response_model=Beneficiaire)
def get_beneficiaire(beneficiaire_id: int):
    with Session(engine) as session:
        beneficiaire = session.get(Beneficiaire, beneficiaire_id)
        if not beneficiaire:
            raise HTTPException(status_code=404, detail="Beneficiaire not found")
        return beneficiaire
