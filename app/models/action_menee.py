from sqlmodel import Field, SQLModel


class ActionMenee(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    action_menee: str
    action_representation_interet_id: int = Field(
        default=None, foreign_key="observation.action_representation_interet_id"
    )
    action_menee_autre: str | None
