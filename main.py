from fastapi import FastAPI, HTTPException

app = FastAPI()

next_id = 1
tasks = []

@app.get("/")

def root():
    return {"message": "Task API is running!"}

@app.get("/posts")

def get_posts():
    return {"posts": ["Post 1", "Post 2", "Post 3"]}

@app.get("/task")

# def get_tasks():
#     return {"task": ["Task 1", "Task 2", "Task 3"]}

@app.get("/users")

def get_users(done: bool = None):
    if done is None:
        return {"users": ["User 1", "User 2", "User 3"]}
    filtered = [t for t in tasks if t["done"] == done]
    return {"users": filtered}

@app.get("/tasks/{task_id}")

def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise HTTPException(status_code=404, detail="Task not found!")


# POST — create a new task
# Body: { "title": "Buy milk" }

@app.post("/tasks")

def create_task(title: str, done: bool = False):
    global next_id
    task = {id: next_id, "title": title, "done": done}
    tasks.append(task)
    next_id += 1
    return task

# DELETE — remove a task
# Example: /tasks/1

@app.delete("/tasks/{task_id}")

def delete_task(task_id: int):
    global next_id
    for i, tasks in enumerate(tasks):
        if tasks["id"] == task_id:
            tasks.pop(i)
            return {"msg": "task Deleted!"}
    raise HTTPException(status_code=404, detail="Task Deleted!")

