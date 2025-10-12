from fastapi import Depends, FastAPI, HTTPException
from sqlmodel import Field, SQLModel, Session, create_engine, select

class List(SQLModel, table=True):  
    id: int = Field(default=None, primary_key=True)
    name: str
    color: str

class Item(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    text: str
    state: str
    list_id: int = Field(default=None, foreign_key="list.id")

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