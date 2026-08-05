from fastapi import FastAPI, HTTPException, Status
from pydantic import BaseModel, Field
from typing import List, Optional

# FastAPI app init
app = FastAPI(
    title="Task API",
    version="1.0",
    description="A simple in-memory CRUD API for managing tasks."
)

# ---------------------------------------------------------
# Data Models (Validation Rules)
# ---------------------------------------------------------
class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, description="Task title cannot be empty")

class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1)
    done: Optional[bool] = None

class Task(BaseModel):
    id: int
    title: str
    done: bool

# ---------------------------------------------------------
# Stage 2: In-Memory Storage (Pre-filled with 3 tasks)
# ---------------------------------------------------------
tasks_db: List[dict] = [
    {"id": 1, "title": "Buy groceries", "done": False},
    {"id": 2, "title": "Complete Week 2 assignment", "done": True},
    {"id": 3, "title": "Read documentation", "done": False},
]

# Helper function to get next available ID
def get_next_id() -> int:
    if not tasks_db:
        return 1
    return max(task["id"] for task in tasks_db) + 1


# ---------------------------------------------------------
# Stage 1: Root & Health Endpoints
# ---------------------------------------------------------
@app.get("/", status_code=status.HTTP_200_OK, tags=["System"])
def get_root():
    """Root endpoint describing the API"""
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks", "/health", "/docs"]
    }

@app.get("/health", status_code=status.HTTP_200_OK, tags=["System"])
def get_health():
    """Health check endpoint"""
    return {"status": "ok"}


# ---------------------------------------------------------
# Stage 2: Read Endpoints (Get All & Single Task)
# ---------------------------------------------------------
@app.get("/tasks", response_model=List[Task], status_code=status.HTTP_200_OK, tags=["Tasks"])
def get_tasks(done: Optional[bool] = None, search: Optional[str] = None):
    """
    Get all tasks. Supports optional filtering by status and search.
    """
    results = tasks_db

    # Optional Stretch Goal: Filtering by status
    if done is not None:
        results = [t for t in results if t["done"] == done]

    # Optional Stretch Goal: Search by title
    if search:
        results = [t for t in results if search.lower() in t["title"].lower()]

    return results

@app.get("/tasks/{task_id}", response_model=Task, status_code=status.HTTP_200_OK, tags=["Tasks"])
def get_task(task_id: int):
    """Get a single task by ID"""
    for task in tasks_db:
        if task["id"] == task_id:
            return task
    
    # 404 Error Handling
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail={"error": f"Task {task_id} not found"}
    )


# ---------------------------------------------------------
# Stage 3: Create Endpoint (POST)
# ---------------------------------------------------------
@app.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED, tags=["Tasks"])
def create_task(task_input: TaskCreate):
    """Create a new task"""
    # Title validation
    if not task_input.title or not task_input.title.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"error": "Title cannot be empty"}
        )

    new_task = {
        "id": get_next_id(),
        "title": task_input.title.strip(),
        "done": False
    }
    tasks_db.append(new_task)
    return new_task


# ---------------------------------------------------------
# Stage 4: Update (PUT) & Delete Endpoints
# ---------------------------------------------------------
@app.put("/tasks/{task_id}", response_model=Task, status_code=status.HTTP_200_OK, tags=["Tasks"])
def update_task(task_id: int, task_input: TaskUpdate):
    """Update a task's title and/or done status"""
    for task in tasks_db:
        if task["id"] == task_id:
            # Validate empty title update
            if task_input.title is not None:
                if not task_input.title.strip():
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail={"error": "Title cannot be empty"}
                    )
                task["title"] = task_input.title.strip()
            
            if task_input.done is not None:
                task["done"] = task_input.done
                
            return task

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail={"error": f"Task {task_id} not found"}
    )

@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Tasks"])
def delete_task(task_id: int):
    """Delete a task by ID"""
    global tasks_db
    for index, task in enumerate(tasks_db):
        if task["id"] == task_id:
            tasks_db.pop(index)
            return  # 204 No Content

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail={"error": f"Task {task_id} not found"}
    )