from pydantic import AwareDatetime
from sqlmodel import Field, SQLModel


class Affiliation(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    denomination_affiliation: str
    identifiant_national_affiliation: str
    type_identifiant_national_affiliation: str
    representants_id: int = Field(
        default=None, foreign_key="representant.representants_id"
    )
    dateCessation: AwareDatetime | None
