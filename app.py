from fastapi import FastAPI, Path, HTTPException, status
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

users = {
    1: {"name":"Lakshan",
        "website":"https://lakshan.me",
        "age": 30,
        "role": "developer"}
}

@app.get("/")
def root():
    return {"messegae":"Welcome to fastAPI tetsing project"}

@app.get("/users/{user_id}")
def get_user(user_id: int = Path(..., description="The ID of the user to get", gt=0, lt=100)):
    if user_id not in users:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return users[user_id]