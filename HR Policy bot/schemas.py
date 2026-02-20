from pydantic import BaseModel, Field
from typing import List

class intentPlan(BaseModel):
    intent: str

class answerPlan(BaseModel):
    answer: str
