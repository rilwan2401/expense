from pydantic import BaseModel
from datetime import datetime

class ExpenseCreate(BaseModel):
    name: str
    amount: float
    category: str9

class ExpenseResponse(BaseModel):
    id: int
    name: str
    amount: float
    category: str
    created_at: datetime

    class Config:
        orm_mode = True