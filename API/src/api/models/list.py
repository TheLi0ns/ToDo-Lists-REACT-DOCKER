from typing import Optional
from pydantic import BaseModel, field_validator
from pydantic_extra_types.color import Color
from sqlmodel import Field, SQLModel

def check_color(c):
    color_obj = Color(c)
    return color_obj.as_hex("long").upper()

class ListTable(SQLModel, table=True):  
    id: int = Field(default=None, primary_key=True)
    name: str
    color: str

class ListCreate(BaseModel):
    name: str
    color: str

    @field_validator("color")
    @classmethod
    def validate_color(cls, c):
        return check_color(c)

    def to_db_model(self):
        return ListTable(name=self.name, color=self.color)

class ListUpdate(BaseModel):
    name: Optional[str] = None
    color: Optional[str] = None

    @field_validator("color")
    @classmethod
    def validate_color(cls, c):
        if c is not None:
            return check_color(c)
        return c

