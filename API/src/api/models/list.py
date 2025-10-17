from enum import Enum
from typing import Optional
from pydantic import BaseModel, field_validator
from pydantic_extra_types.color import Color
from sqlmodel import Field, SQLModel

class ListColor(str, Enum):
    RED = "red"
    ORANGE = "orange"
    AMBER = "amber"
    YELLOW = "yellow"
    LIME = "lime"
    GREEN = "green"
    EMERALD = "emerald"
    TEAL = "teal"
    CYAN = "cyan"
    SKY = "sky"
    BLUE = "blue"
    INDIGO = "indigo"
    VIOLET = "violet"
    PURPLE = "purple"
    FUCHSIA = "fuchsia"
    PINK = "pink"
    ROSE = "rose"
    SLATE = "slate"
    GRAY = "gray"
    ZINC = "zinc"
    NEUTRAL = "neutral"
    STONE = "stone"

    @classmethod
    def from_int(cls, index: int):
        if index < list(cls).__len__() and index >= 0:
            return list(cls)[index]

def check_color(c):
    if isinstance(c, ListColor):
        return c
    
    if isinstance(c, int):
        return ListColor.from_int(c)
    
    if isinstance(c, str):
        for color in ListColor:
            if color.value.upper() == c.upper():
                return color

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

