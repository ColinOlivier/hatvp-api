from pydantic import AwareDatetime
from sqlmodel import Field, SQLModel


class ObjetActivite(SQLModel, table=True):
    activite_id: int | None = Field(default=None, primary_key=True)
    exercices_id: int = Field(default=None, foreign_key="exercice.exercices_id")
    date_publication_activite: AwareDatetime
    identifiant_fiche: str
    objet_activite: str
