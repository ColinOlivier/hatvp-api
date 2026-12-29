from fastapi import APIRouter, HTTPException, Query
from sqlmodel import Session, select

from ...database import engine
from ...models import Observation

router = APIRouter()


@router.get("/observations", response_model=list[Observation])
def get_observations(
    offset: int = 0,
    limit: int = Query(default=100, le=100, ge=1),  # validation
):
    query = select(Observation)
    with Session(engine) as session:
        return session.exec(query.offset(offset).limit(limit)).all()


@router.get("/observations/{observation_id}", response_model=Observation)
def get_observation(observation_id: int):
    with Session(engine) as session:
        observation = session.get(Observation, observation_id)
        if not observation:
            raise HTTPException(status_code=404, detail="Observation not found")
        return observation
