from sqlmodel import Field, SQLModel


class Collaborateur(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    civilite_collaborateur: str
    fonction_collaborateur: str | None
    nom_collaborateur: str
    prenom_collaborateur: str
    representants_id: int = Field(
        default=None, foreign_key="representant.representants_id"
    )
    nom_prenom_collaborateur: str
