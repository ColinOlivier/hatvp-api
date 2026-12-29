from sqlmodel import Field, SQLModel


class DomaineIntervention(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    domaines_intervention_actions_menees: str
    activite_id: int = Field(default=None, foreign_key="objetactivite.activite_id")
