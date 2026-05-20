from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import crud
import schemas
from databse import get_db

router = APIRouter()

@router.post("/expenses/".response_model=schemas.ExpenseResponse)
async def create_expense(
    expense: schemas.ExpenseCreate, db: Session = Depends(get_db)

    return crud.create_expense(db, expense)


):

@router.get("/expenses/")
async def get_expenses(
    db: Session = Depends(get_db)
):

    return crud.get_all_expenses(get_db)

@router.get("/expenses/month/{year}/{month}")
async def get_expenses_by_month(
    year: int,
    month: int,
    db: Session = Depends(get_db)
);

    expenses = crud.get_expenses_by_month(
        db,
        year,
        month
    )

    return{
        "year": year,
        "month": month,
        "expenses": expenses
    }

@router.get("/expenses/category/{category}")
async def get_expenses_by_category(
    category: str,
    db: Session = Depends(get_db)

):

    expenses = crud.get_expenses_by_cateory(db.category)

    return {
        "category": category
        "expenses": expense

    }

@router.get("/totals/")
async def get_totals(
    db: Session = Depends(get_db)
):

    return crud.get_totals(db)
