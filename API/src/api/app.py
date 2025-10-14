from typing import Union
from fastapi import Depends, FastAPI, HTTPException
from pydantic import field_validator
from pydantic_extra_types.color import Color
from sqlmodel import Field, SQLModel, Session, create_engine, select
from enum import Enum

class List(SQLModel, table=True):  
    id: int = Field(default=None, primary_key=True)
    name: str
    color: str

    @field_validator("color", mode="before")
    def check_color(cls, c):
        color_obj = Color(c)
        return color_obj.as_hex("long").upper()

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

class Item(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    text: str
    state: ItemState = Field(default=ItemState.TODO)
    list_id: int = Field(default=None, foreign_key="list.id")

    @field_validator(
        'state', mode="before", json_schema_input_type=Union[int, str]
    )
    def validate_state(cls, v):
        if v is None:
            return ItemState.TODO
            
        if isinstance(v, ItemState):
            return v
            
        if isinstance(v, int):
            return ItemState.from_int(v)
            
        if isinstance(v, str):            
            for state in ItemState:
                if state.value.upper() == v.upper():
                    return state

DATABASE_URL = "sqlite:///data.db"
engine = create_engine(DATABASE_URL)
SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

app = FastAPI()

@app.get("/")
def live():
    return {"live" : "Hello World"}

@app.get("/lists", response_model=list[List])
def get_lists(session: Session = Depends(get_session)):
    lists = session.exec(select(List)).all()

    return lists

@app.get("/lists/{list_id}", response_model=List)
def get_list(list_id: int, session: Session = Depends(get_session)):
    list = session.get(List, list_id)
    if not list:
        raise HTTPException(status_code=404, detail="Lista non trovata")
    
    return list

@app.post("/lists", response_model=List)
def create_list(list: List, session: Session = Depends(get_session)):
    session.add(list)
    session.commit()
    session.refresh(list)

    return list

@app.put("/lists/{list_id}", response_model=List)
def update_list(list_id: int, updated_list: List, session: Session = Depends(get_session)):
    list = session.get(List, list_id)
    if not list:
        raise HTTPException(status_code=404, detail="Lista non trovata")
    
    list.name = updated_list.name
    list.color = updated_list.color
    session.commit()
    session.refresh(list)

    return list

@app.delete("/lists/{list_id}")
def delete_list(list_id: int, session: Session = Depends(get_session)):
    list = session.get(List, list_id)
    if not list:
        raise HTTPException(status_code=404, detail="Lista non trovata")
    
    session.delete(list)
    session.commit()

    return {"message": "Lista eliminata con successo"}

@app.get("/items", response_model=list[Item])
def get_items(list_id: int = None, session: Session = Depends(get_session)):
    if list_id is None:
        items = session.exec(select(Item)).all()

        return items
    
    list = session.get(List, list_id)
    if not list:
        raise HTTPException(status_code=404, detail="Lista non trovata")

    items = session.exec(select(Item).where(Item.list_id == list_id)).all()

    return items

@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int, session: Session = Depends(get_session)):
    item = session.get(Item, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item non trovato")
    
    return item
    
@app.post("/items", response_model=Item)
def create_items(item: Item, session: Session = Depends(get_session)):
    list = session.get(List, item.list_id)
    if not list:
        raise HTTPException(status_code=400, detail="Lista non esistente")

    session.add(item)
    session.commit()
    session.refresh(item)

    return item

@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: int, update_item: Item, session: Session = Depends(get_session)):
    item = session.get(Item, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item non trovato")
    
    item.text = update_item.text
    item.state = update_item.state
    item.list_id = update_item.list_id
    session.commit()
    session.refresh(item)

    return item

@app.delete("/items/{item_id}", response_model=Item)
def delete_item(item_id: int, session: Session = Depends(get_session)):
    item = session.get(Item, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item non trovato")
    
    session.delete(item)
    session.commit()

    return {"message": "Item eliminato con successo"}