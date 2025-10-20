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

class ListPinShape(str, Enum):
    SQUARE = "square"
    CIRCLE = "circle"

    @classmethod
    def from_int(cls, index: int):
        if index < list(cls).__len__() and index >= 0:
            return list(cls)[index]

class ListPinColor(str, Enum):
    ORANGE = "orange"
    YELLOW = "yellow"
    GREEN = "green"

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

def check_pinShape(s):
    if isinstance(s, ListPinShape):
        return s
    
    if isinstance(s, int):
        return ListPinShape.from_int(s)
    
    if isinstance(s, str):
        for shape in ListPinShape:
            if shape.value.upper() == s.upper():
                return shape

def check_pinColor(pc):
    if isinstance(pc, ListPinColor):
        return pc
    
    if isinstance(pc, int):
        return ListPinColor.from_int(pc)
    
    if isinstance(pc, str):
        for shape in ListPinColor:
            if shape.value.upper() == pc.upper():
                return shape

class ListTable(SQLModel, table=True):  
    id: int = Field(default=None, primary_key=True)
    name: str
    color: str
    pinColor: str
    pinShape: str

class ListCreate(BaseModel):
    name: str
    color: str
    pinColor: str
    pinShape: str

    @field_validator("color")
    @classmethod
    def validate_color(cls, c):
        return check_color(c)

    @field_validator("pinColor")
    @classmethod
    def validate_pinColor(cls, pc):
        return check_pinColor(pc)
    
    @field_validator("pinShape")
    @classmethod
    def validate_pinShape(cls, s):
        return check_pinShape(s)

    def to_db_model(self):
        return ListTable(name=self.name, color=self.color, pinColor=self.pinColor, pinShape=self.pinShape)

class ListUpdate(BaseModel):
    name: Optional[str] = None
    color: Optional[str] = None
    pinColor: Optional[str] = None
    pinShape: Optional[str] = None

    @field_validator("color")
    @classmethod
    def validate_color(cls, c):
        if c is not None:
            return check_color(c)
        return c
    
    @field_validator("pinColor")
    @classmethod
    def validate_pinColor(cls, pc):
        if pc is not None:
            return check_pinColor(pc)
        return pc
    
    @field_validator("pinShape")
    @classmethod
    def validate_pinShape(cls, s):
        if s is not None:
            return check_pinShape(s)
        return s

