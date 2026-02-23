from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from src.agent import TaskManagerAgent

app = FastAPI(
    title="AI Task Manager Agent",
    description="An AI-powered task manager using LangChain + Groq + ChromaDB",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

agent = TaskManagerAgent()

class TaskInput(BaseModel):
    text: str

class StatusUpdate(BaseModel):
    status: str

class ChatInput(BaseModel):
    message: str

@app.get("/")
def root():
    return {"message": "AI Task Manager Agent is running!", "status": "ok"}

@app.post("/tasks/add")
def add_task(task: TaskInput):
    try:
        result = agent.add_task(task.text)
        return {"success": True, "task": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/tasks")
def get_tasks():
    try:
        tasks = agent.get_all_tasks()
        return {"success": True, "tasks": tasks, "count": len(tasks)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/tasks/search")
def search_tasks(query: str):
    try:
        results = agent.search_tasks(query)
        return {"success": True, "results": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.put("/tasks/{task_id}/status")
def update_status(task_id: int, update: StatusUpdate):
    try:
        success = agent.update_task_status(task_id, update.status)
        if not success:
            raise HTTPException(status_code=404, detail="Task not found")
        return {"success": True, "message": f"Task {task_id} updated to {update.status}"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    try:
        success = agent.delete_task(task_id)
        if not success:
            raise HTTPException(status_code=404, detail="Task not found")
        return {"success": True, "message": f"Task {task_id} deleted"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/chat")
def chat(chat_input: ChatInput):
    try:
        response = agent.chat(chat_input.message)
        return {"success": True, "response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)