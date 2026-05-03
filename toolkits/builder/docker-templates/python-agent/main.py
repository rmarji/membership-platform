"""
FastAPI Agent Template
Healthcheck included, structured for production
"""
from fastapi import FastAPI
from pydantic import BaseModel
import os

app = FastAPI(title="Agent API", version="1.0.0")

class TaskRequest(BaseModel):
    prompt: str
    context: dict = {}

@app.get("/health")
async def health():
    """Health check endpoint for container monitoring"""
    return {"status": "healthy", "service": "agent-api"}

@app.post("/task")
async def process_task(request: TaskRequest):
    """Main task processing endpoint"""
    # TODO: Implement your agent logic here
    return {
        "status": "completed",
        "input": request.prompt,
        "output": "Task processed successfully"
    }

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
