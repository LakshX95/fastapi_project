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

class User(BaseModel):
    name: str
    age: int
    home: str
    role: str

class updateUser(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    home: Optional[str] = None
    role: Optional[str] = None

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

#www.abc.com/users/1
#Create a user
@app.post("/users/{user_id}", status_code=status.HTTP_201_CREATED)
def create_user(user_id:int, user:User):
    if user_id in users:
        raise HTTPException(status_code=400, detail= "user alredy exists!")
    users[user_id] = user.dict()
    return user

#Update a user
@app.put("/users/{user_id}")
def update_user(user_id:int, user:updateUser):
    if user_id not in users:
        raise HTTPException(status_code=404, detail= "user not found!")
    currunt_user = users[user_id]

    if user.name is not None:
        currunt_user["name"] = user.name
    if user.age is not None:
        currunt_user["age"] = user.age
    if user.home is not None:
        currunt_user["home"] = user.home
    if user.role is not None:
        currunt_user["role"] = user.role
    return currunt_user


#Delete a user

#Search for a user