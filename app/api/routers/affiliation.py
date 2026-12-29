from datetime import date, timedelta

from fastapi import APIRouter, HTTPException, Query
from sqlmodel import Session, select

from ...database import engine
from ...models import Affiliation

router = APIRouter()


@router.get("/affiliations", response_model=list[Affiliation])
def get_affiliations(
    offset: int = 0,
    limit: int = Query(default=100, le=100, ge=1),  # validation
    denomination_affiliation: str | None = None,
    identifiant_national_affiliation: str | None = None,
    type_identifiant_national_affiliation: str | None = None,
    representants_id: int | None = None,
    dateCessation_on: date | None = Query(default=None, description="Date exacte"),  # noqa: B008
    dateCessation_after: date | None = Query(
        default=None, description="Cessation après cette date"
    ),
    dateCessation_before: date | None = Query(
        default=None, description="Cessation  avant cette date"
    ),
):
    query = select(Affiliation)

    if denomination_affiliation:
        query = query.where(
            Affiliation.denomination_affiliation.contains(denomination_affiliation)  # ty: ignore[missing-attribute]
        )

    if identifiant_national_affiliation:
        query = query.where(
            Affiliation.identifiant_national_affiliation.contains(
                identifiant_national_affiliation
            )
        )

    if type_identifiant_national_affiliation:
        query = query.where(
            Affiliation.type_identifiant_national_affiliation.contains(
                type_identifiant_national_affiliation
            )
        )

    if representants_id:
        query = query.where(Affiliation.representants_id == representants_id)

    if dateCessation_on is not None:
        query = query.where(
            Affiliation.dateCessation >= dateCessation_on,  # ty: ignore[unsupported-operator]
            Affiliation.dateCessation < dateCessation_on + timedelta(days=1),  # ty: ignore[unsupported-operator]
        )

    if dateCessation_after is not None:
        query = query.where(Affiliation.dateCessation > dateCessation_after)  # ty: ignore[unsupported-operator]
    if dateCessation_before is not None:
        query = query.where(Affiliation.dateCessation < dateCessation_before)  # ty: ignore[unsupported-operator]

    with Session(engine) as session:
        return session.exec(query.offset(offset).limit(limit)).all()


@router.get("/affiliations/{affiliation_id}", response_model=Affiliation)
def get_affiliation(affiliation_id: int):
    with Session(engine) as session:
        affiliation = session.get(Affiliation, affiliation_id)
        if not affiliation:
            raise HTTPException(status_code=404, detail="Affiliation not found")
        return affiliation
