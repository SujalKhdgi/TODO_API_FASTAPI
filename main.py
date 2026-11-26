from fastapi import FastAPI
from pydantic import BaseModel

todos=[]

app=FastAPI()

class Todo(BaseModel):
    id:int
    task:str
    completed:bool

@app.post("/todos")
def create_todo(todo:Todo):
    todos.append(todo)
    return{
        "todo":todo
    }

@app.get("/todos")
def get_todo():
    return todos

@app.get("/todos/{todo_id}")
def get_todo_id(todo_id:int):
    for todo in todos:
        if todo.id==todo_id:
            return todo 
    
@app.put("/todos/{todo_id}")
def update_todo(todo_id:int, updated_todo:Todo):
    for index, todo in enumerate(todos):
        if todo.id==todo_id:
            todos[index]=updated_todo
            return {
                "message":"todos updated",
                "data": updated_todo 
            }



@app.delete("/todos/{todo_id}")
def delete_todo(todo_id:int):
    for index,todo in enumerate(todos):
        if todo.id==todo_id:
            todos.pop(index)