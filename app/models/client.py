from pydantic import AwareDatetime
from sqlmodel import Field, SQLModel


class Client(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    representants_id: int = Field(
        default=None, foreign_key="representant.representants_id"
    )
    ancienClient: bool | None
    dateAjout: AwareDatetime | None
    dateCessation: AwareDatetime | None
    dateDesactivation: AwareDatetime | None
    denomination_client: str
    identifiant_national_client: str
    type_identifiant_national_client: str
