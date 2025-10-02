from typing import Annotated, Literal, Union
from pydantic import BaseModel, Field

class Deposit(BaseModel):
    type: Literal["deposit"]
    destination: str
    amount: int = Field(gt=0)

class Withdraw(BaseModel):
    type: Literal["withdraw"]
    origin: str
    amount: int = Field(gt=0)

class Transfer(BaseModel):
    type: Literal["transfer"]
    origin: str
    destination: str
    amount: int = Field(gt=0)

EventPayload = Annotated[
    Union[Deposit, Withdraw, Transfer],
    Field(discriminator="type")
]

  
