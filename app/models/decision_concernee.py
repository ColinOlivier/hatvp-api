from sqlmodel import Field, SQLModel


class DecisionConcernee(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    decision_concernee: str
    action_representation_interet_id: int = Field(
        default=None, foreign_key="observation.action_representation_interet_id"
    )
