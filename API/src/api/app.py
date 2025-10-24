import os
from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import SQLModel, Session, create_engine, select
from api.models.list import ListTable, ListCreate, ListUpdate
from api.models.item import ItemTable, ItemCreate, ItemUpdate

engine = create_engine(os.getenv('DATABASE_URL', 'sqlite:///data.db'))
SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def live():
    return {"live" : "Hello World"}

@app.get("/lists", response_model=list[ListTable])
def get_lists(session: Session = Depends(get_session)):
    lists = session.exec(select(ListTable)).all()

    return lists

@app.get("/lists/{list_id}", response_model=ListTable)
def get_list(list_id: int, session: Session = Depends(get_session)):
    list = session.get(ListTable, list_id)
    if not list:
        raise HTTPException(status_code=404, detail="Lista non trovata")
    
    return list

@app.post("/lists", response_model=ListTable)
def create_list(list: ListCreate, session: Session = Depends(get_session)):
    list = list.to_db_model()

    session.add(list)
    session.commit()
    session.refresh(list)

    return list

@app.put("/lists/{list_id}", response_model=ListTable)
def update_list(list_id: int, updated_list: ListUpdate = None, session: Session = Depends(get_session)):    
    list = session.get(ListTable, list_id)
    if not list:
        raise HTTPException(status_code=404, detail="Lista non trovata")
    
    if updated_list is None:
        return list

    if updated_list.name is not None:
        list.name = updated_list.name
    
    if updated_list.color is not None:
        list.color = updated_list.color

    if updated_list.pinColor is not None:
        list.pinColor = updated_list.pinColor

    if updated_list.pinShape is not None:
        list.pinShape = updated_list.pinShape
    
    session.commit()
    session.refresh(list)

    return list

@app.delete("/lists/{list_id}")
def delete_list(list_id: int, session: Session = Depends(get_session)):
    list = session.get(ListTable, list_id)
    if not list:
        raise HTTPException(status_code=404, detail="Lista non trovata")
    
    session.delete(list)
    session.commit()

    return {"message": "Lista eliminata con successo"}

@app.get("/items", response_model=list[ItemTable])
def get_items(list_id: int = None, session: Session = Depends(get_session)):
    if list_id is None:
        items = session.exec(select(ItemTable)).all()

        return items
    
    list = session.get(ListTable, list_id)
    if not list:
        raise HTTPException(status_code=404, detail="Lista non trovata")

    items = session.exec(select(ItemTable).where(ItemTable.list_id == list_id)).all()

    return items

@app.get("/items/{item_id}", response_model=ItemTable)
def get_item(item_id: int, session: Session = Depends(get_session)):
    item = session.get(ItemTable, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item non trovato")
    
    return item
    
@app.post("/items", response_model=ItemTable)
def create_items(item: ItemCreate, session: Session = Depends(get_session)):
    list = session.get(ListTable, item.list_id)
    if not list:
        raise HTTPException(
            status_code=422, 
            detail = {
                "loc": ["body", "list_id"],
                "msg": "Foreign key violation - list_id not found",
                "type": "value_error.foreign_key"
            }
        )

    item = item.to_db_table()

    session.add(item)
    session.commit()
    session.refresh(item)

    return item

@app.put("/items/{item_id}", response_model=ItemTable)
def update_item(item_id: int, updated_item: ItemUpdate = None, session: Session = Depends(get_session)):    
    item = session.get(ItemTable, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item non trovato")
    
    if updated_item is None:
            return item

    if updated_item.text is not None:
        item.text = updated_item.text

    if updated_item.state is not None:
        item.state = updated_item.state
    
    if updated_item.list_id is not None:
        item.list_id = updated_item.list_id
    
    session.commit()
    session.refresh(item)

    return item

@app.delete("/items/{item_id}", response_model=ItemTable)
def delete_item(item_id: int, session: Session = Depends(get_session)):
    item = session.get(ItemTable, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item non trovato")
    
    session.delete(item)
    session.commit()

    return {"message": "Item eliminato con successo"}