from sqlmodel import Field, SQLModel


class Observation(SQLModel, table=True):
    action_representation_interet_id: int | None = Field(default=None, primary_key=True)
    observation: str | None
    activite_id: int = Field(default=None, foreign_key="objetactivite.activite_id")
