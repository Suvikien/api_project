from typing import Annotated

#fastAPI
from fastapi import FastAPI, Query, HTTPException, Depends
from pydantic import BaseModel

#SQLALCHEMY
from database import engine, SessionLocal, Base
from models import Drink
from sqlalchemy.orm import Session
app = FastAPI()

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal() #Opens session
    try:
        yield db # waits for the db to do its work
    finally:
        db.close() #after its done its work, it finally closes it.

class AddDrink(BaseModel): # This is a Pydantic model
    name: str
    description: str | None = None

@app.get('/drinks')
async def get_drinks(search: Annotated[str | None, Query(min_length=2, max_length=20)] = None, db: Session = Depends(get_db)): # Inside Depends() is what runs get_db function. get_db allows it to run automatically without manually opening and closing session
    data = db.query(Drink).all()
    if search:
        return{"drinks": data, "search": search}
    return {"drinks": data}

@app.get('/drinks/{drink_id}') # We are GETting, grabbing data
async def get_drink(drink_id: int, db: Session = Depends(get_db)):
    data = db.query(Drink).filter(Drink.id == drink_id).first() # .filter(Drink.id == drink.id) is asking for rows where the id matches what the user passed in the URL
    if data is None:
        raise HTTPException(status_code=404, detail="Drink not found")
    return {"drink": data}

@app.post('/drinks') # WE are POSTing, adding more data
async def create_drink(drink: AddDrink, db: Session = Depends(get_db)): #drink is what the user sends
    new_drink = Drink(name=drink.name, description=drink.description) # creates the new model
    db.add(new_drink) # adds the model into the db
    db.commit() # finalizes it
    db.refresh(new_drink) # refreshes
    return {"drink": new_drink}

@app.delete('/drinks/{drink_id}')
async def delete_drink(drink_id: int, db: Session = Depends(get_db)):
    data = db.query(Drink).filter(Drink.id == drink_id).first() # db.query(Drink) is basically opening the Drink table
    if data is None:
        raise HTTPException(status_code=404, detail="Drink not found")
    db.delete(data)
    db.commit()
    return {"message": "Drink deleted"}