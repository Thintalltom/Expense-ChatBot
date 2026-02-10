from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from classifier import classify_expense

app = FastAPI()

class ExpenseRequest(BaseModel):
    description: str

@app.post("/classify")
def classify_expense_endpoint(request: ExpenseRequest):
    try:
        result = classify_expense(request.description)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))