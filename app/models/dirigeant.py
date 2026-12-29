from sqlmodel import Field, SQLModel


class Dirigeant(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    civilite_dirigeant: str
    fonction_dirigeant: str | None
    nom_dirigeant: str
    prenom_dirigeant: str
    representants_id: int = Field(
        default=None, foreign_key="representant.representants_id"
    )
    nom_prenom_dirigeant: str
