from fastapi import FastAPI
from pydantic import BaseModel as BaseMModel

app = FastAPI()
class Student(BaseMModel):
    age: int
    name: str
    

@app.get("/")
def home():
    return {"message": "this is home page"}


@app.get("/about")
def about():
    return {"message": "this is about page"}

@app.post("/Student")
def create_student(student: Student):
    return {
        "message": "Student created successfully",
        "name": student.name,
        "age": student.age
    }
