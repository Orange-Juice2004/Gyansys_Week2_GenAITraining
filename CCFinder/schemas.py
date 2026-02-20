from pydantic import BaseModel, Field
from typing import List

class commodityEntities(BaseModel):
    commodity_name: str

class intentPlan(BaseModel):
    intent: str
    entities: commodityEntities

class hsnPlan(BaseModel):
    code: str
    chapter: str
    heading: str
    subheading: str

class chapterPlan(BaseModel):
    index: List[str]
    name: List[str]

class outputPlan(BaseModel):
    hsn : List[str]
    description : List[str]
    explanation : List[str]
