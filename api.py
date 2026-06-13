# api.py

from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel

from main import generate_ai_response
from auth import verify_token

app = FastAPI()


# -----------------------------
# STEP 8: Request Model
# -----------------------------
class TaskRequest(BaseModel):
    task: str


# -----------------------------
# STEP 9: Health Endpoint
# -----------------------------
@app.get("/")
def home():
    return {
        "status": "running",
        "message": "AI Productivity Assistant API"
    }


# -----------------------------
# STEP 10 + 11 + 12: Generate Endpoint
# -----------------------------
@app.post("/generate")
def generate(
    request: TaskRequest,
    auth: bool = Depends(verify_token)
):

    try:
        # Validation
        if not request.task.strip():
            raise HTTPException(
                status_code=400,
                detail="Task cannot be empty"
            )

        # AI Response
        response = generate_ai_response(request.task)

        # Save output to file
        with open(
            "outputs/response.txt",
            "w",
            encoding="utf-8"
        ) as file:
            file.write(response)

        return {
            "task": request.task,
            "response": response
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# -----------------------------
# STEP 13: Optional GET /outputs
# -----------------------------
@app.get("/outputs")
def read_output():

    try:
        with open(
            "outputs/response.txt",
            "r",
            encoding="utf-8"
        ) as file:
            data = file.read()

        return {
            "saved_output": data
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )