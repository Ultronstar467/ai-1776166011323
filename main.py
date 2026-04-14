from fastapi import FastAPI, HTTPException, status
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

class CalculatorRequest(BaseModel):
    num1: float
    num2: float

app = FastAPI()

# Mount static files (like CSS) from the current directory
app.mount("/static", StaticFiles(directory="."), name="static")

@app.get("/", response_class=FileResponse)
async def read_root():
    """Serves the index.html file for the frontend."""
    return FileResponse("index.html")

@app.post("/add")
async def add(request: CalculatorRequest):
    """Adds two numbers."""
    result = request.num1 + request.num2
    return {"result": result}

@app.post("/subtract")
async def subtract(request: CalculatorRequest):
    """Subtracts the second number from the first."""
    result = request.num1 - request.num2
    return {"result": result}

@app.post("/multiply")
async def multiply(request: CalculatorRequest):
    """Multiplies two numbers."""
    result = request.num1 * request.num2
    return {"result": result}

@app.post("/divide")
async def divide(request: CalculatorRequest):
    """Divides the first number by the second, handling division by zero."""
    if request.num2 == 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot divide by zero"
        )
    result = request.num1 / request.num2
    return {"result": result}