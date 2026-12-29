from sqlmodel import Field, SQLModel


class MinistereAaiApi(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    action_representation_interet_id: int = Field(
        default=None, foreign_key="observation.action_representation_interet_id"
    )
    responsable_public: str
    departement_ministeriel: str | None
    responsable_public_ou_dpt_ministeriel_autre: str | None
