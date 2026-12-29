from fastapi import APIRouter, HTTPException, Query
from sqlmodel import Session, select

from ...database import engine
from ...models import MinistereAaiApi

router = APIRouter()


@router.get("/ministere_aai_apis", response_model=list[MinistereAaiApi])
def get_ministere_aai_apis(
    offset: int = 0,
    limit: int = Query(default=100, le=100, ge=1),  # validation
):
    query = select(MinistereAaiApi)
    with Session(engine) as session:
        return session.exec(query.offset(offset).limit(limit)).all()


@router.get(
    "/ministere_aai_apis/{ministere_aai_api_id}", response_model=MinistereAaiApi
)
def get_ministere_aai_api(ministere_aai_api_id: int):
    with Session(engine) as session:
        ministere_aai_api = session.get(MinistereAaiApi, ministere_aai_api_id)
        if not ministere_aai_api:
            raise HTTPException(status_code=404, detail="MinistereAaiApi not found")
        return ministere_aai_api
