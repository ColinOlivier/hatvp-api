from sqlmodel import Field, SQLModel


class Beneficiaire(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    beneficiaire_action_menee: str
    action_representation_interet_id: int = Field(
        default=None, foreign_key="observation.action_representation_interet_id"
    )
    action_menee_en_propre: int
