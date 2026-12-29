from sqlmodel import Field, SQLModel


class NiveauIntervention(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    niveau_intervention: str
    representants_id: int = Field(
        default=None, foreign_key="representant.representants_id"
    )
