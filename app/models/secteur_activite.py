from sqlmodel import Field, SQLModel


class SecteurActivite(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    secteur_activite: str
    representants_id: int = Field(
        default=None, foreign_key="representant.representants_id"
    )
