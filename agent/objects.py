# Import Pydantic's base model and field configuration tools.
from pydantic import BaseModel, Field


# Define the expected response format for an agent answer.
class Answer(BaseModel):
    # Store the text response to provide to the user.
    answer: str = Field(description="The answer that is needed for the user question")

    # Track whether the conversation should continue or end.
    conversation: bool = Field(
        description=(
            "Indicates whether the conversation should continue. Set to False after "
            "the agent makes a refund decision; set to True if more discussion is needed."
        ),
        default=True,
    )


# Define the information required for a purchased item.
class PurchaseItem(BaseModel):
    # Store the purchased item's name.
    name: str = Field(description="Name of the item purchased")