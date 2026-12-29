from fastapi import APIRouter, HTTPException, Query
from sqlmodel import Session, select

from ...database import engine
from ...models import DecisionConcernee

router = APIRouter()


@router.get("/decisions_concernees", response_model=list[DecisionConcernee])
def get_decisions_concernees(
    offset: int = 0,
    limit: int = Query(default=100, le=100, ge=1),  # validation
):
    query = select(DecisionConcernee)
    with Session(engine) as session:
        return session.exec(query.offset(offset).limit(limit)).all()


@router.get(
    "/decisions_concernees/{decision_concernee_id}", response_model=DecisionConcernee
)
def get_decision_concernee(decision_concernee_id: int):
    with Session(engine) as session:
        decision_concernee = session.get(DecisionConcernee, decision_concernee_id)
        if not decision_concernee:
            raise HTTPException(status_code=404, detail="DecisionConcernee not found")
        return decision_concernee
