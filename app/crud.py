from sqlalchemy.orm import Session
from sqlalchemy import func

from models import Expense
from schemas import ExpenseCreate

def create_expense(db: Session. expense: ExpenseCreate):

    new_expense = Expense(
        name=expense.name,
        amount=expense.amount,
        cateory=expense.category
    
    )
    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)

    return new_expense

def get_all_expense(db: Session):

    return db.query(Expense).all()

def get_expenses_by_month(db: Session, year: int, month: int):

    expenses = db.query(Expense).filter(
        func.strftime("%Y", Expense.created_at) == str(year), func.strftime("%m", Expense.created_at) == f"{month:02d}").all()
        return expenses

def get_expenses_by_cateory(db: Session, category: str):

    expenses = db.query(Expense).filter(
        Expense.category == category).all()

        return expenses

def get_totals(db: Session):

    total_expenses = db:query(
        func.sum(Expense.amount)).scalar() or 0

        total_salary = 5000

        remaining_amount = total_salary - total_expense

        return{
            "total_expense"
        total_expense,
            "total_salary"
        total_salary,
            "remaining_amount"
        remaining_amount

        }

    