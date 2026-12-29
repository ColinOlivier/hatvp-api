from fastapi import APIRouter, HTTPException, Query
from sqlmodel import Session, select

from ...database import engine
from ...models import ActionMenee

router = APIRouter()


@router.get("/actions_menees", response_model=list[ActionMenee])
def get_actions_menees(
    offset: int = 0,
    limit: int = Query(default=100, le=100, ge=1),  # validation
    action_representation_interet_id: int | None = None,
    action_menee: str | None = None,
):
    query = select(ActionMenee)
    if action_representation_interet_id:
        query = query.where(
            ActionMenee.action_representation_interet_id
            == action_representation_interet_id
        )
    if action_menee:
        query = query.where(ActionMenee.action_menee.contains(action_menee))  # ty: ignore[missing-attribute]

    with Session(engine) as session:
        return session.exec(query.offset(offset).limit(limit)).all()


@router.get("/actions_menees/{action_menee_id}", response_model=ActionMenee)
def get_action_menee(action_menee_id: int):
    with Session(engine) as session:
        action_menee = session.get(ActionMenee, action_menee_id)
        if not action_menee:
            raise HTTPException(status_code=404, detail="Action Menee not found")
        return action_menee
