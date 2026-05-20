from fastapi import FastAPI

from database import Base, engine
from routes.expenses import router as expense_router

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Expense Management API",
    version="1.0.0"
)

# Include Routes
app.include_router(expense_router)


@app.get("/")
async def root():
    return {
        "message": "Expense Management API Running Successfully"
    }
