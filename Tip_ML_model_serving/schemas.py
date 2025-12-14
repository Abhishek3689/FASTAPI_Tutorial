from pydantic import BaseModel,Field
from typing import List,Optional,Annotated,Literal

class input_schema(BaseModel):
    sex:Literal['Male','Female']
    smoker:Literal['Yes','No']
    day:str
    time:Literal['Dinner','Lunch']
    total_bill:float
    size:int

class output_schema(BaseModel):
    tip:float