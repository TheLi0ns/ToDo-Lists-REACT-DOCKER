from typing import Optional
from pydantic import BaseModel, field_validator
from sqlmodel import Field, SQLModel
from enum import Enum

class ItemState(str, Enum):
    EMPTY = ""
    TODO = "ToDo"
    IN_PROGRESS = "In corso"
    DONE = "Completato"

    def from_int(i: int):
        switcher = {
            0: ItemState.EMPTY,
            1: ItemState.TODO,
            2: ItemState.IN_PROGRESS,
            3: ItemState.DONE
        }

        return switcher.get(i)

def check_state(s):
    if s is None:
        return ItemState.TODO
        
    if isinstance(s, ItemState):
        return s
        
    if isinstance(s, int):
        return ItemState.from_int(s)
        
    if isinstance(s, str):            
        for state in ItemState:
            if state.value.upper() == s.upper():
                return state

class ItemTable(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    text: str
    state: str
    list_id: int = Field(default=None, foreign_key="listtable.id")


class ItemCreate(BaseModel):
    text: str
    state: ItemState | int | str
    list_id: int

    @field_validator('state', mode="before")
    @classmethod
    def validate_state(cls, v):
        return check_state(v)

    def to_db_table(self):
        print(self.state.value if isinstance(self.state, ItemState) else self.state)
        return ItemTable(text = self.text, state = self.state.value if isinstance(self.state, ItemState) else self.state, list_id=self.list_id)

class ItemUpdate(BaseModel):
    text: Optional[str] = None
    state: Optional[ItemState | int | str] = None
    list_id: Optional[int] = None


    @field_validator('state', mode="before")
    @classmethod
    def validate_state(cls, s):
        if s is None:
            return s
        
        return check_state(s)

