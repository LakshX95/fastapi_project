from fastapi import FastAPI, HTTPException, Path, status
from typing import Optional
from pydantic import BaseModel

app = FastAPI()

users = {
    1 :{
    "name": "Lakshan Attanayake",
    "age": 30,
    "home": "Ratnapura",
    "role": "Python Developer", 
}
}

#Endpoints
#Landing page
@app.get("/")
def root():
    return {"messege": "Welcome to FastAPI tutes!"}

#Get users
@app.get("/users/{user_id}")
def get_user(user_id:int = Path(..., description="The ID you want to get", gt=0, lt=100)):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="user not found!")
    return users[user_id]