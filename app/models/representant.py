from datetime import datetime
from zoneinfo import ZoneInfo

from pydantic import AwareDatetime, field_validator
from sqlmodel import Field, SQLModel

PARIS = ZoneInfo("Europe/Paris")
DATE_FIELDS = (
    "dateCessation",
    "derniere_publication_activite",
    "date_premiere_publication",
)


class Representant(SQLModel, table=True):
    representants_id: int | None = Field(default=None, primary_key=True)
    adresse: str | None
    code_postal: str | None
    dateCessation: AwareDatetime | None
    derniere_publication_activite: AwareDatetime | None
    date_premiere_publication: AwareDatetime
    declaration_organisation_appartenance: bool
    declaration_tiers: bool
    denomination: str
    identifiant_national: str
    activites_publiees: bool
    page_facebook: str | None
    page_linkedin: str | None
    page_twitter: str | None
    site_web: str | None
    motifDesinscription: str | None
    motivationDesinscription: str | None
    nom_usage_HATVP: str | None
    pays: str | None
    sigle_HATVP: str | None
    type_identifiant_national: str
    ville: str | None
    label_categorie_organisation: str | None
    categorieOrganisation_notifSansChiffreAffaire: str | None

    @field_validator(*DATE_FIELDS, mode="before")
    @classmethod
    def parse_hatvp_date(cls, v):
        if v is None or (isinstance(v, str) and not v.strip()):
            return None
        if isinstance(v, str):
            return datetime.strptime(v.strip(), "%d/%m/%Y %H:%M:%S").replace(
                tzinfo=PARIS
            )
        return v
