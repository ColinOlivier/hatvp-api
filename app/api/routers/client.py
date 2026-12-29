from fastapi import APIRouter, HTTPException, Query
from sqlmodel import Session, select

from ...database import engine
from ...models import Client

router = APIRouter()


@router.get("/clients", response_model=list[Client])
def get_clients(
    offset: int = 0,
    limit: int = Query(default=100, le=100, ge=1),  # validation
):
    query = select(Client)
    with Session(engine) as session:
        return session.exec(query.offset(offset).limit(limit)).all()


@router.get("/clients/{client_id}", response_model=Client)
def get_client(client_id: int):
    with Session(engine) as session:
        client = session.get(Client, client_id)
        if not client:
            raise HTTPException(status_code=404, detail="Client not found")
        return client
