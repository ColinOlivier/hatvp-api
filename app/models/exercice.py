from pydantic import AwareDatetime
from sqlmodel import Field, SQLModel


class Exercice(SQLModel, table=True):
    exercices_id: int | None = Field(default=None, primary_key=True)
    representants_id: int = Field(
        default=None, foreign_key="representant.representants_id"
    )
    date_debut: AwareDatetime
    date_fin: AwareDatetime
    exercice_sans_activite: bool
    nombre_activites: int
    publicationCourante_dispenseDeclaration: bool
    publicationCourante_activitesRIE: bool
    declaration_incomplete: bool
    publicationCourante_dateLd: str | None
    date_publication: AwareDatetime | None
    exercice_sans_CA: bool | None
    montant_depense: str | None
    nombre_salaries: str | None
    publicationCourante_commentaire: str | None
    chiffre_affaires: str | None
    annee_debut: int
    annee_fin: int
    montant_depense_inf: int
    montant_depense_sup: float
    ca_inf: int
    ca_sup: float
